// A small, deterministic director for the workstation scenes. It describes
// poses only: the renderer owns artwork, movement, lighting and props.
const STATES = new Set(['idle', 'searching', 'analyzing', 'waiting', 'complete', 'attention', 'empty']);
const CHANNELS = ['scene', 'seated', 'turn', 'laptop', 'lid', 'detective', 'help', 'typing', 'inspect', 'wave', 'walk'];
const ZERO = Object.fromEntries(CHANNELS.map(key => [key, 0]));
const EPSILON = 1e-7;
const clamp = value => Math.max(0, Math.min(1, value));
const ease = value => value * value * (3 - 2 * value);
const isWork = value => value === 'searching' || value === 'analyzing';
const stateName = value => STATES.has(value) ? value : 'idle';

/**
 * Normalized scene poses, with three-to-four-second arrivals and
 * approximately three-second departures. update() caps long frame gaps at 250 ms so a
 * backgrounded tab does not skip the whole performance on its next frame.
 * setState() never changes physical channels; interrupted phases start from
 * the last rendered pose. still=true immediately chooses a quiet final pose.
 */
export function createSamiWorkDirector({state: initialState = 'idle'} = {}) {
  let state = stateName(initialState), activeWork = null, pose = {...ZERO};
  let phase = 'idle', elapsed = 0, phaseTime = 0, phaseProgress = 0;
  let queue = [], current = null, plan = '', dirty = true, wasStill = false;
  let completedWave = false;

  function snapshot() {
    return {...pose, phase, state, activeWork, elapsed, phaseTime, phaseProgress};
  }

  function desiredWork() {
    return isWork(state) ? state : state === 'waiting' ? activeWork : null;
  }

  const step = (name, duration, target, walking = false) => ({name, duration, target, walking});

  function entry(kind) {
    const steps = [
      step('lower-hands', .25, {help: 0, wave: 0, typing: 0, inspect: 0}),
      step('walk-to-desk', .9, {scene: 1, turn: 1}, true),
      step('sit-down', .55, {seated: 1}),
    ];
    if (kind === 'searching') steps.push(
      step('take-out-laptop', .55, {laptop: 1}),
      step('open-laptop', .65, {lid: 1}),
      step('start-typing', .65, {typing: state === 'waiting' ? 0 : 1}),
    );
    else steps.push(
      {...step('put-on-detective-outfit', .8, {detective: .5}), span: .5},
      {...step('arrange-case-files', .7, {detective: 1}), span: .5},
      step('start-inspecting', 1.05, {inspect: state === 'waiting' ? 0 : 1}),
    );
    return steps;
  }

  function exit(kind) {
    const steps = [step('finish-current-task', .25, {typing: 0, inspect: 0, wave: 0, help: 0})];
    if (kind === 'searching') steps.push(
      step('close-laptop', .6, {lid: 0}),
      step('put-away-laptop', .4, {laptop: 0}),
      step('stand-up', .5, {seated: 0}),
      step('walk-back', .85, {scene: 0, turn: 0}, true),
    );
    else steps.push(
      step('put-away-case-files', .9, {detective: 0}),
      step('stand-up', .7, {seated: 0}),
      step('walk-back', 1.15, {scene: 0, turn: 0}, true),
    );
    return steps;
  }

  function planNext() {
    dirty = false;
    current = null;
    queue = [];
    const targetWork = desiredWork();
    if (activeWork && activeWork !== targetWork) {
      plan = 'exit';
      queue = exit(activeWork);
      return;
    }
    if (targetWork) {
      activeWork = targetWork;
      plan = 'entry';
      queue = entry(targetWork);
      // An already seated detective must not briefly undress before resuming.
      if (targetWork === 'analyzing' && pose.detective > .5) {
        queue = queue.filter(item => item.name !== 'put-on-detective-outfit');
      }
      return;
    }
    plan = 'gesture';
    if (state === 'attention') {
      queue = [step('lower-wave', .25, {wave: 0}), step('raise-help-sign', .6, {help: 1})];
    } else if (state === 'complete' && !completedWave) {
      queue = [
        step('put-away-help-sign', .35, {help: 0}),
        step('raise-greeting', .45, {wave: 1}),
        {...step('ready-wave', 1.2, {wave: 1}), hold: true},
        step('lower-greeting', .55, {wave: 0}),
      ];
    } else {
      queue = [step('settle', .35, {...ZERO})];
    }
  }

  function finishPlan() {
    if (plan === 'exit') {
      activeWork = null;
      dirty = true;
      return;
    }
    if (plan === 'gesture' && state === 'complete') completedWave = true;
    phase = state === 'waiting' && activeWork ? 'waiting-at-desk' :
      activeWork === 'searching' ? 'typing' : activeWork === 'analyzing' ? 'inspecting' : state;
    phaseTime = 0;
    phaseProgress = 0;
    plan = '';
  }

  function beginStep() {
    while (queue.length) {
      const next = queue.shift();
      const target = {...pose, ...next.target, walk: 0};
      let distance = Math.max(...CHANNELS.map(key => Math.abs(target[key] - pose[key])));
      // Reaching the same target needs no pause. Short interrupted movements
      // keep the same speed rather than taking an entire new phase duration.
      if (distance < EPSILON && !next.hold) continue;
      current = {...next, from: {...pose}, target, time: 0,
        walkAmplitude: Math.max(Math.abs(target.scene - pose.scene), Math.abs(target.turn - pose.turn)),
        duration: next.duration * (next.hold ? 1 : Math.min(1, distance / (next.span || 1)))};
      phase = next.name;
      phaseTime = 0;
      phaseProgress = 0;
      return true;
    }
    finishPlan();
    return false;
  }

  function settleStill() {
    const work = desiredWork();
    activeWork = work;
    pose = {...ZERO};
    if (work) {
      Object.assign(pose, {scene: 1, seated: 1, turn: 1});
      if (work === 'searching') Object.assign(pose, {laptop: 1, lid: 1});
      else pose.detective = 1;
    } else if (state === 'attention') pose.help = 1;
    queue = [];
    current = null;
    plan = '';
    dirty = false;
    if (state === 'complete') completedWave = true;
    phase = work ? state === 'waiting' ? 'waiting-at-desk' : work === 'searching' ? 'typing' : 'inspecting' : state;
    phaseTime = 0;
    phaseProgress = 0;
  }

  return {
    setState(next) {
      next = stateName(next);
      if (next !== state) {
        state = next;
        completedWave = false;
        dirty = true;
      }
      return snapshot();
    },
    update(dt, still = false) {
      if (still) {
        settleStill();
        wasStill = true;
        return snapshot();
      }
      if (wasStill) {
        dirty = true;
        wasStill = false;
      }
      let remaining = Number.isFinite(dt) && dt > 0 ? Math.min(.25, dt) : 0;
      if (!remaining) return snapshot();
      elapsed += remaining;
      // Finite guard is a fallback against a future accidental zero-time cycle.
      for (let guard = 0; remaining > EPSILON && guard < 48; guard++) {
        if (dirty) planNext();
        if (!current) {
          if (!queue.length && !plan) {
            phaseTime += remaining;
            break;
          }
          if (!beginStep()) continue;
        }
        const advance = Math.min(remaining, current.duration - current.time);
        current.time += advance;
        remaining -= advance;
        const progress = clamp(current.time / current.duration), blend = ease(progress);
        phaseProgress = progress;
        for (const key of CHANNELS) pose[key] = clamp(current.from[key] + (current.target[key] - current.from[key]) * blend);
        if (current.walking) pose.walk = clamp(pose.walk + Math.sin(Math.PI * progress) * (1 - current.from.walk) * current.walkAmplitude);
        phaseTime = current.time;
        if (progress >= 1 - EPSILON) {
          pose = {...current.target};
          current = null;
          if (!queue.length) finishPlan();
        }
      }
      return snapshot();
    },
    stats: snapshot,
  };
}
