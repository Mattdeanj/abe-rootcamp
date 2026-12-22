// Desk-stage props in the mascot's 1254px artwork coordinates (y points down).
// Local textures are drawn once; no images, fonts, or scripts are fetched.
export function createSamiWorkProps(T) {
  const group = new T.Group();
  group.name = 'sami-work-stage';
  const geometries = new Set(), materials = new Set(), textures = new Set();
  let disposed = false;
  const clamp = value => Math.max(0, Math.min(1, Number(value) || 0));
  const material = (color, extra = {}) => {
    const result = new T.MeshStandardMaterial({color, roughness: .48, metalness: .06, side: T.DoubleSide, transparent: true, depthTest: false, depthWrite: false, ...extra});
    materials.add(result); return result;
  };
  const surface = (map, extra = {}) => {
    const result = new T.MeshBasicMaterial({map, side: T.DoubleSide, transparent: true, depthTest: false, depthWrite: false, ...extra});
    materials.add(result); return result;
  };
  const addGroup = (parent, name, position = [0, 0, 0]) => {
    const result = new T.Group(); result.name = name; result.position.set(...position); parent.add(result); return result;
  };
  const mesh = (parent, geometry, mat, position = [0, 0, 0], order = 20) => {
    geometries.add(geometry); const result = new T.Mesh(geometry, mat);
    result.position.set(...position); result.renderOrder = order; parent.add(result); return result;
  };
  function rounded(w, h, r, depth = 3) {
    const s = new T.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
    s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    const g = new T.ExtrudeGeometry(s, {depth, bevelEnabled: true, bevelSize: 2, bevelThickness: 1.5, bevelSegments: 3, curveSegments: 8, steps: 1});
    g.translate(0, 0, -depth / 2); return g;
  }
  const plate = (parent, w, h, r, mat, position, depth = 3, order = 20) => mesh(parent, rounded(w, h, r, depth), mat, position, order);
  function rod(parent, a, b, radius, mat, order = 20, endRadius = radius) {
    const start = new T.Vector3(...a), end = new T.Vector3(...b), delta = end.clone().sub(start);
    const result = mesh(parent, new T.CylinderGeometry(endRadius, radius, delta.length(), 16), mat, start.clone().add(end).multiplyScalar(.5).toArray(), order);
    result.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), delta.normalize()); return result;
  }
  function polygon(parent, points, mat, z, order = 20) {
    const shape = new T.Shape(); points.forEach(([x, y], i) => i ? shape.lineTo(x, y) : shape.moveTo(x, y)); shape.closePath();
    return mesh(parent, new T.ShapeGeometry(shape), mat, [0, 0, z], order);
  }
  function texture(width, height, draw) {
    const canvas = document.createElement('canvas'); canvas.width = width; canvas.height = height;
    draw(canvas.getContext('2d'), width, height);
    const result = new T.CanvasTexture(canvas); result.colorSpace = T.SRGBColorSpace; result.flipY = false;
    result.anisotropy = 4; textures.add(result); return result;
  }
  function imagePlane(parent, w, h, map, position, order = 21, extra = {}) {
    return mesh(parent, new T.PlaneGeometry(w, h), surface(map, extra), position, order);
  }
  function imageQuad(parent, points, map, z, order = 20, extra = {}) {
    const geometry = new T.BufferGeometry();
    geometry.setAttribute('position', new T.Float32BufferAttribute(points.flatMap(p => [p[0], p[1], z]), 3));
    geometry.setAttribute('uv', new T.Float32BufferAttribute([0, 0, 1, 0, 1, 1, 0, 1], 2));
    geometry.setIndex([0, 1, 2, 0, 2, 3]); geometry.computeVertexNormals();
    return mesh(parent, geometry, surface(map, extra), [0, 0, 0], order);
  }
  const finish = {
    wood: material(0x825035, {roughness: .63}), darkWood: material(0x54352c),
    walnutEdge: material(0x77472d), chair: material(0x344650, {roughness: .8}),
    chairEdge: material(0x1b2c36), metal: material(0x59656b, {metalness: .65, roughness: .33}),
    silver: material(0xbec9d1, {metalness: .6, roughness: .32}), rim: material(0xe3e8ec, {metalness: .4, roughness: .25}),
    bezel: material(0x172c3a, {roughness: .7}), key: material(0x2b3b46, {roughness: .7}),
    paper: material(0xfff9e7, {roughness: .95, metalness: 0}), folder: material(0xc7a06c, {roughness: .85}),
    red: material(0xa8362c), brass: material(0xbb8d43, {metalness: .62, roughness: .3}),
    handle: material(0x49342a), glass: material(0xb9e9f4, {transparent: true, opacity: .16, depthWrite: false, roughness: .05, metalness: .1})
  };

  const ground = addGroup(group, 'work-stage-ground');
  const shadowTexture = texture(256, 128, (ctx, w, h) => {
    const gradient = ctx.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
    gradient.addColorStop(0, 'rgba(36,47,48,.18)'); gradient.addColorStop(.45, 'rgba(36,47,48,.08)'); gradient.addColorStop(1, 'rgba(36,47,48,0)');
    ctx.fillStyle = gradient; ctx.fillRect(0, 0, w, h);
  });
  imagePlane(ground, 1030, 105, shadowTexture, [700, 1014, -40], 3, {transparent: true, depthWrite: false});

  const chair = addGroup(group, 'sami-desk-chair');
  const chairBack = plate(chair, 208, 266, 43, finish.chairEdge, [245, 672, -35], 22, 5); chairBack.rotation.z = -.12;
  const upholstery = plate(chair, 186, 243, 36, finish.chair, [245, 668, -20], 7, 5); upholstery.rotation.z = -.12;
  rod(chair, [245, 792, -28], [338, 899, -28], 13, finish.metal, 5);
  const seat = plate(chair, 350, 62, 26, finish.chairEdge, [400, 858, 12], 32, 5); seat.rotation.z = -.025;
  plate(chair, 338, 39, 17, finish.chair, [400, 846, 31], 10, 5).rotation.z = -.025;
  rod(chair, [380, 880, -5], [380, 985, -5], 15, finish.metal, 5);
  rod(chair, [380, 978, -5], [270, 1012, 6], 9, finish.metal, 5);
  rod(chair, [380, 978, -5], [490, 1013, 6], 9, finish.metal, 5);
  rod(chair, [380, 978, -5], [390, 1022, 29], 9, finish.metal, 5);
  for (const [x, y] of [[270, 1012], [490, 1013], [390, 1022]]) plate(chair, 26, 21, 7, finish.chairEdge, [x, y, 15], 12, 5);

  const desk = addGroup(group, 'sami-walnut-desk');
  // The projected tabletop remains readable in the small extension panel.
  const topPoints = [[472, 797], [1020, 753], [1183, 830], [630, 894]];
  rod(desk, [1010, 791, -40], [1025, 979, -40], 15, finish.darkWood, 19, 12);
  rod(desk, [510, 835, -30], [495, 980, -30], 15, finish.darkWood, 19, 12);
  rod(desk, [653, 896, 70], [632, 1029, 70], 17, finish.wood, 20, 12);
  rod(desk, [1148, 846, 70], [1162, 1000, 70], 17, finish.wood, 20, 12);
  polygon(desk, [[630, 891], [1183, 828], [1183, 854], [630, 919]], finish.darkWood, 91);
  polygon(desk, [[472, 797], [630, 891], [630, 919], [472, 823]], finish.walnutEdge, 90);
  const woodTexture = texture(1024, 256, (ctx, w, h) => {
    const gradient = ctx.createLinearGradient(0, 0, 0, h); gradient.addColorStop(0, '#ae7650'); gradient.addColorStop(.5, '#a26b45'); gradient.addColorStop(1, '#895438');
    ctx.fillStyle = gradient; ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 27; i++) {
      ctx.beginPath(); ctx.strokeStyle = `rgba(71,38,25,${.04 + (i % 3) * .025})`; ctx.lineWidth = 1 + i % 3;
      const y = i * 10; ctx.moveTo(0, y); ctx.bezierCurveTo(w * .3, y - 8, w * .65, y + 9, w, y - 3); ctx.stroke();
    }
    ctx.fillStyle = 'rgba(255,238,209,.18)'; ctx.fillRect(0, 0, w, 5);
  });
  imageQuad(desk, topPoints, woodTexture, 94);
  rod(desk, [632, 895, 96], [1177, 832, 96], 2, finish.wood, 20);

  const laptop = addGroup(group, 'sami-research-laptop', [817, 741, 118]);
  // A real hinged screen and oblique base, not an edge-on slab. The same
  // rotation closes the screen precisely onto the keyboard's plane.
  const u = new T.Vector3(.9, .15, .4).normalize();
  const v = new T.Vector3(0, 1, 0).addScaledVector(u, -u.y).normalize();
  const n = new T.Vector3().crossVectors(u, v).normalize();
  laptop.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(u, v, n));
  const base = addGroup(laptop, 'keyboard-deck'); base.rotation.x = -2.05;
  plate(base, 334, 242, 12, finish.silver, [0, -121, 0], 11, 21);
  plate(base, 318, 225, 9, finish.rim, [0, -121, -7], 2, 21);
  const keyGeometry = rounded(21, 21, 3, 2);
  for (let row = 0; row < 4; row++) for (let col = 0; col < 12; col++) mesh(base, keyGeometry, finish.key, [(col - 5.5) * 24.5, -39 - row * 27, -10], 22);
  plate(base, 132, 18, 4, finish.key, [0, -155, -10], 2, 22);
  plate(base, 107, 49, 6, finish.silver, [0, -199, -10], 1, 22);
  plate(base, 102, 44, 5, finish.rim, [0, -199, -11], 1, 22);
  rod(laptop, [-147, 0, 0], [147, 0, 0], 7, finish.metal, 23);
  const lid = addGroup(laptop, 'hinged-laptop-screen');
  plate(lid, 334, 242, 13, finish.silver, [0, -121, 0], 11, 23);
  plate(lid, 320, 227, 10, finish.bezel, [0, -121, 7], 2, 24);
  const screenTexture = texture(900, 600, (ctx, w, h) => {
    const gradient = ctx.createLinearGradient(0, 0, w, h); gradient.addColorStop(0, '#1e627c'); gradient.addColorStop(1, '#173146');
    ctx.fillStyle = gradient; ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#e9f8fc'; ctx.beginPath(); ctx.roundRect(56, 51, w - 112, h - 98, 18); ctx.fill();
    ctx.fillStyle = '#a8352a'; ctx.fillRect(56, 51, w - 112, 14);
    ctx.fillStyle = '#284b61'; ctx.font = 'bold 45px Arial'; ctx.fillText('RESEARCH', 99, 128);
    ctx.fillStyle = '#bed3dd'; ctx.fillRect(99, 158, 443, 10);
    for (let i = 0; i < 6; i++) { ctx.fillStyle = i === 1 || i === 4 ? '#b8d4df' : '#cddde4'; ctx.fillRect(99, 194 + i * 44, i % 3 === 0 ? 390 : 440, 12); }
    ctx.fillStyle = '#cfdee5'; ctx.fillRect(594, 160, 151, 273);
    for (let i = 0; i < 3; i++) { ctx.fillStyle = ['#5e9aa6', '#a8c6ce', '#cf9c6f'][i]; ctx.fillRect(615 + i * 35, 386 - i * 50, 22, 27 + i * 50); }
    ctx.fillStyle = '#3e7e93'; ctx.beginPath(); ctx.roundRect(100, 469, 230, 38, 12); ctx.fill();
    ctx.fillStyle = '#e8f5f8'; ctx.font = 'bold 21px Arial'; ctx.fillText('FINDING EVIDENCE', 114, 495);
  });
  const screen = imagePlane(lid, 303, 207, screenTexture, [0, -122, 12], 25);
  const cursor = plate(lid, 4, 12, 1, material(0x2a6879, {emissive: 0x2a6879, emissiveIntensity: .3}), [-101, -47, 14], 1, 26);
  const statusLight = mesh(lid, new T.SphereGeometry(2.5, 10, 8), material(0xb7ebf7, {emissive: 0x9bdef3, emissiveIntensity: 1}), [0, -234, 10], 26);
  // Clearance above the keys at the hinge's closed angle. Without this offset
  // the keyboard would poke through the lid while it closes.
  for (const part of lid.children) part.position.z -= 22;
  const screenLight = new T.PointLight(0xa5ddff, 0, 800, 1.2); screenLight.position.set(750, 630, 260); group.add(screenLight);

  const papers = addGroup(group, 'sami-investigation-files');
  // Hold an upright folder close to the face. The left hand supports its
  // lower outside edge while the right hand keeps the lens over the eye.
  const filePoints = [[654, 642], [827, 623], [888, 769], [715, 798]];
  polygon(papers, filePoints.map(([x, y]) => [x + 7, y + 5]), finish.darkWood, 108, 23);
  polygon(papers, filePoints, finish.folder, 111, 23);
  polygon(papers, [[659, 639], [670, 619], [730, 612], [739, 633]], finish.folder, 111, 23);
  const pageTexture = texture(750, 570, (ctx, w, h) => {
    ctx.fillStyle = '#fffaf0'; ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#aa392f'; ctx.font = 'bold 52px Georgia'; ctx.fillText('CASE FILE', 47, 77);
    ctx.fillStyle = '#bfb7a9'; ctx.fillRect(48, 103, 650, 4);
    ctx.fillStyle = '#48585c'; ctx.font = 'bold 23px Arial'; ctx.fillText('FOLLOW THE EVIDENCE', 48, 148);
    for (let i = 0; i < 9; i++) { ctx.fillStyle = '#a1a6a4'; ctx.fillRect(48, 190 + i * 32, i % 3 === 0 ? 450 : 640, 7); }
    ctx.strokeStyle = '#ac4a36'; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(326, 289, 194, 39, -.06, 0, Math.PI * 2); ctx.stroke();
  });
  imageQuad(papers, [[674, 653], [819, 638], [866, 761], [726, 781]], pageTexture, 116, 24);
  rod(desk, [1070, 789, 119], [1004, 743, 119], 5, finish.red, 25);
  rod(desk, [1004, 743, 119], [994, 736, 119], 3, finish.brass, 25, .6);

  const magnifier = addGroup(group, 'sami-investigation-magnifier', [826, 648, 175]);
  const lens = mesh(magnifier, new T.CircleGeometry(64, 48), finish.glass, [0, 0, 1], 35); lens.scale.y = .9;
  mesh(magnifier, new T.TorusGeometry(68, 8, 12, 56), finish.brass, [0, 0, 0], 35).scale.y = .9;
  mesh(magnifier, new T.TorusGeometry(59, 2, 8, 48), finish.metal, [0, 0, 2], 35).scale.y = .9;
  rod(magnifier, [-41, 46, 0], [-58, 65, 0], 8, finish.brass, 35);
  rod(magnifier, [-58, 65, 0], [-80, 90, 0], 13, finish.handle, 35, 11);
  mesh(magnifier, new T.SphereGeometry(12, 16, 12), finish.handle, [-80, 90, 0], 35);
  const shine = material(0xffffff, {emissive: 0xffffff, emissiveIntensity: .25, transparent: true, opacity: .65, depthWrite: false});
  const highlight = mesh(magnifier, new T.TorusGeometry(48, 3, 8, 24, Math.PI * .34), shine, [0, 0, 4], 36); highlight.rotation.z = Math.PI * 1.1; highlight.scale.y = .9;

  const help = addGroup(group, 'sami-help-sign', [662, 800, 220]);
  rod(help, [0, 44, -15], [0, 240, -15], 14, finish.darkWood, 35, 12);
  plate(help, 315, 147, 15, finish.darkWood, [0, 0, 0], 17, 35);
  const helpTexture = texture(900, 420, (ctx, w, h) => {
    const gradient = ctx.createLinearGradient(0, 0, 0, h); gradient.addColorStop(0, '#c68b53'); gradient.addColorStop(1, '#a96b3e'); ctx.fillStyle = gradient; ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 18; i++) { ctx.strokeStyle = 'rgba(96,49,25,.12)'; ctx.lineWidth = i % 3 + 1; ctx.beginPath(); ctx.moveTo(0, i * 26); ctx.bezierCurveTo(270, i * 26 + 13, 520, i * 26 - 8, w, i * 26); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(91,48,25,.55)'; ctx.lineWidth = 6; ctx.strokeRect(20, 20, w - 40, h - 40);
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = 'bold 245px Georgia';
    ctx.fillStyle = 'rgba(75,39,25,.5)'; ctx.fillText('HELP', w / 2 + 4, h / 2 + 22);
    ctx.fillStyle = '#fff8dc'; ctx.fillText('HELP', w / 2, h / 2 + 15);
  });
  imagePlane(help, 301, 134, helpTexture, [0, 0, 10], 36);
  for (const x of [-140, 140]) for (const y of [-54, 54]) mesh(help, new T.SphereGeometry(3.5, 10, 8), finish.brass, [x, y, 12], 37);

  const anchors = {
    laptopHinge: [817, 741, 118], typingLeft: [705, 760, 190], typingRight: [825, 775, 185],
    files: [770, 707, 125], fileGrip: [697, 778, 180], lensCenter: [454, 555, 175], magnifierGrip: [374, 645, 175],
    helpGrip: [662, 928, 205], chairSeat: [400, 846, 31]
  };
  function update({time = 0, still = false, pose = {}} = {}) {
    if (disposed) return;
    const scene = clamp(pose.scene), laptopAmount = clamp(pose.laptop), detective = clamp(pose.detective), helpAmount = clamp(pose.help);
    const sceneVisible = scene > .002;
    desk.visible = chair.visible = ground.visible = sceneVisible;
    const entryOffset = (1 - scene) * 95;
    desk.position.x = entryOffset; desk.position.y = (1 - scene) * 20;
    chair.position.x = -(1 - scene) * 80; ground.scale.x = Math.max(.001, scene);
    laptop.visible = laptopAmount > .002; laptop.scale.setScalar(Math.max(.001, laptopAmount));
    laptop.position.set(817 + (1 - laptopAmount) * 72, 741 + (1 - laptopAmount) * 77, 118);
    // Derive wrists from the actual key rows, not independent screen-space
    // guesses that can leave one glove typing alongside the laptop.
    laptop.updateWorldMatrix(true, true);
    anchors.typingLeft = new T.Vector3(-70, -100, -12).applyMatrix4(base.matrixWorld).add(new T.Vector3(-18, 5, 0)).toArray();
    anchors.typingRight = new T.Vector3(60, -75, -12).applyMatrix4(base.matrixWorld).add(new T.Vector3(-18, 5, 0)).toArray();
    const open = clamp(pose.lid); lid.rotation.x = -2.05 + open * 2.05;
    screen.visible = cursor.visible = statusLight.visible = open > .2;
    cursor.visible = cursor.visible && (still || Math.sin(time * 4.5) > -.2);
    screenLight.intensity = scene * laptopAmount * open * 7;
    papers.visible = detective > .002; papers.position.set((1 - detective) * 120, (1 - detective) * 95, 0);
    // The supporting wrist belongs beside the near, lower folder edge. A
    // grip on the far edge made the entire forearm disappear behind the file
    // and left a raised typing palm floating in front of the paper.
    anchors.fileGrip = [697 + papers.position.x, 778 + papers.position.y, 180];
    magnifier.visible = detective > .002; magnifier.scale.setScalar(Math.max(.001, detective));
    const moving = !still && clamp(pose.inspect) > .02;
    const sweepX = moving ? Math.sin(time * .85) * 6 : 0, sweepY = moving ? Math.sin(time * 1.7) * 4 : 0;
    magnifier.position.set(454 + sweepX, 555 + sweepY + (1 - detective) * 80, 175);
    magnifier.rotation.z = 0;
    magnifier.rotation.y = 0;
    const grip = new T.Vector3(-80, 90, 0).applyEuler(magnifier.rotation).add(magnifier.position);
    anchors.magnifierGrip = grip.toArray(); anchors.lensCenter = magnifier.position.toArray();
    help.visible = helpAmount > .002; help.scale.setScalar(Math.max(.001, helpAmount));
    help.position.y = 800 + (1 - helpAmount) * 230;
    help.rotation.z = still ? -.035 : -.035 + Math.sin(time * 1.6) * .025 * helpAmount;
    anchors.helpGrip = new T.Vector3(0, 128, -15).applyEuler(help.rotation).add(help.position).toArray();
  }
  update();
  return {
    group, anchors, update,
    stats: {geometries: geometries.size, materials: materials.size, textures: textures.size},
    dispose() {
      if (disposed) return; disposed = true;
      for (const geometry of geometries) geometry.dispose();
      for (const mat of materials) mat.dispose();
      for (const map of textures) map.dispose();
      group.clear();
    }
  };
}
