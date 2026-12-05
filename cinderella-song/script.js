(function () {
  // Grid tinggi agar bentuk piksel ASCII huruf dan detail gambar terlihat persis seperti di layar video
  const COLS = 114;
  const ASPECT = 1.75;
  const RAMP = " .:-=+*#%@";
  const FONT = "700 100px Arial, Helvetica, sans-serif";

  // Timeline disamakan 1:1 dengan setiap adegan di video (0.0s - 41.0s)
  const TIMELINE = [
    { t: 0.0,  lines: [{ text: "CINDERELLA", color: "#f2e03d" }, { text: "MAC MILLER", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 3.1,  lines: [], art: null },
    { t: 3.9,  lines: [{ text: "I Been Waitin'", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 4.8,  lines: [{ text: "All Night For", color: "#f5f5f5" }, { text: "This", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 5.9,  lines: [{ text: "Moment", color: "#e57373" }], art: null, fx: "pink_flash" },
    { t: 6.9,  lines: [{ text: "I Been Waitin'", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 7.9,  lines: [{ text: "All Year For", color: "#f5f5f5" }, { text: "This", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 9.0,  lines: [{ text: "Moment", color: "#f5f5f5" }], art: null, fx: "red_pulse" },
    { t: 10.1, lines: [], art: null },
    { t: 10.7, lines: [{ text: "I Been", color: "#f5f5f5" }, { text: "Picturin'", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 11.7, lines: [{ text: "You Takin' Off", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 12.9, lines: [{ text: "Your Clothes", color: "#f5f5f5" }, { text: "For Me", color: "#f2e03d" }], art: null, fx: "snap" },
    { t: 14.0, lines: [], art: null },
    { t: 14.4, lines: [{ text: "I Been", color: "#f5f5f5" }, { text: "Literally", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 15.5, lines: [{ text: "Curvin' All", color: "#f2e03d" }, { text: "These Hoes", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 16.9, lines: [{ text: "FOR YOU", color: "#f5f5f5" }], art: "wave_ribbon", fx: "snap" },
    { t: 17.9, lines: [{ text: "Daddy Told", color: "#f5f5f5" }, { text: "You, Better", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 19.0, lines: [{ text: "Your A** Home", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 20.3, lines: [], art: "carriage", fx: "snap" },
    { t: 21.1, lines: [{ text: "Cinderella", color: "#f2e03d" }], art: "carriage", fx: "snap" },
    { t: 21.9, lines: [{ text: "Better Get", color: "#f2e03d" }], art: "carriage", fx: "snap" },
    { t: 22.8, lines: [{ text: "Your A** Home", color: "#f5f5f5" }], art: "carriage", fx: "snap" },
    { t: 24.1, lines: [{ parts: [{ t: "Man, I ", c: "#f5f5f5" }, { t: "Swear", c: "#f2e03d" }] }], art: null, fx: "snap" },
    { t: 25.1, lines: [{ text: "That Parents", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 26.1, lines: [{ text: "Just Dont", color: "#f5f5f5" }, { text: "Understand", color: "#d668c7" }], art: null, fx: "snap" },
    { t: 27.3, lines: [], art: null },
    { t: 27.8, lines: [{ parts: [{ t: "You", c: "#c244cf" }, { t: " Ain't", c: "#f5f5f5" }] }, { text: "Gotta Be", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 28.9, lines: [{ text: "Old To Be", color: "#f5f5f5" }, { parts: [{ t: "A ", c: "#f5f5f5" }, { t: "Man", c: "#f2e03d" }] }], art: null, fx: "snap" },
    { t: 30.2, lines: [], art: null },
    { t: 30.8, lines: [{ text: "Take My Hand", color: "#f2e03d" }], art: "hands_reach", fx: "snap" },
    { t: 32.5, lines: [{ text: "Come W Me", color: "#f2e03d" }], art: "hands_hold", fx: "snap" },
    { t: 33.8, lines: [], art: "hands_release", fx: "snap" },
    { t: 34.4, lines: [{ text: "TO MY", color: "#f5f5f5" }], art: null, fx: "snap" },
    { t: 35.3, lines: [{ text: "ROOM", color: "#f5f5f5" }], art: "door_open", fx: "snap" },
    { t: 38.0, lines: [], art: "dome_spin", fx: "snap" },
    { t: 40.8, lines: [], art: null }
  ];
  const TOTAL_DURATION = 41.2;

  const $ = id => document.getElementById(id);
  const canvas = $("stage"), ctx = canvas.getContext("2d");
  const audio = $("audio"), panel = $("panel"), hud = $("hud"), statusEl = $("status");
  const off = document.createElement("canvas");
  const octx = off.getContext("2d", { willReadFrequently: true });

  let cols, rows, cw, ch;
  let mode = "sim";
  let simStart = performance.now();
  let currentIdx = -2, slideStart = 0;
  let cachedText = null;

  function resize() {
    const dpr = window.devicePixelRatio || 1;
    canvas.width = innerWidth * dpr;
    canvas.height = innerHeight * dpr;
    cols = COLS;
    cw = canvas.width / cols;
    ch = cw * ASPECT;
    rows = Math.max(1, Math.floor(canvas.height / ch));
    off.width = cols;
    off.height = rows;
    currentIdx = -2;
  }
  addEventListener("resize", resize);
  resize();

  function getElapsed() {
    if (mode === "audio" && !audio.paused) return audio.currentTime;
    return ((performance.now() - simStart) / 1000) % TOTAL_DURATION;
  }

  function getSlideIndex(t) {
    let idx = 0;
    for (let i = 0; i < TIMELINE.length; i++) {
      if (TIMELINE[i].t <= t) idx = i;
      else break;
    }
    return idx;
  }

  function buildTextGrid(slide) {
    if (!slide || !slide.lines || !slide.lines.length) return null;

    octx.clearRect(0, 0, cols, rows);
    octx.save();
    octx.scale(1, 1 / ASPECT);
    octx.font = FONT;
    octx.textBaseline = "middle";

    const hasCarriage = slide.art === "carriage";
    const maxH = hasCarriage ? rows * ASPECT * 0.23 : rows * ASPECT * 0.56;
    const centerY = hasCarriage ? rows * ASPECT * 0.16 : rows * ASPECT * 0.50;

    const lineWidths = slide.lines.map(item => {
      if (item.parts) return item.parts.reduce((acc, p) => acc + octx.measureText(p.t).width, 0);
      return octx.measureText(item.text).width;
    });
    const widest = Math.max(...lineWidths, 1);

    const byWidth = (100 * cols * 0.92) / widest;
    const byHeight = maxH / (slide.lines.length * 1.18);
    const size = Math.min(byWidth, byHeight);

    octx.font = FONT.replace("100px", size + "px");
    const lh = size * 1.18;
    const startY = centerY - ((slide.lines.length - 1) * lh) / 2;

    slide.lines.forEach((item, i) => {
      const y = startY + i * lh;
      if (item.parts) {
        const totalW = item.parts.reduce((acc, p) => acc + octx.measureText(p.t).width, 0);
        let curX = cols / 2 - totalW / 2;
        octx.textAlign = "left";
        item.parts.forEach(p => {
          octx.fillStyle = p.c;
          octx.fillText(p.t, curX, y);
          curX += octx.measureText(p.t).width;
        });
      } else {
        octx.textAlign = "center";
        octx.fillStyle = item.color || "#f5f5f5";
        octx.fillText(item.text, cols / 2, y);
      }
    });

    octx.restore();
    const d = octx.getImageData(0, 0, cols, rows).data;
    const val = new Float32Array(cols * rows);
    const colStr = new Array(cols * rows);

    for (let i = 0; i < val.length; i++) {
      const a = d[i * 4 + 3];
      val[i] = Math.min(1, (a / 255) * 1.2);
      if (a > 15) {
        colStr[i] = `rgb(${d[i * 4]},${d[i * 4 + 1]},${d[i * 4 + 2]})`;
      }
    }
    return { val, colStr };
  }

  // Kuda berjalan dengan 4 kaki mengayun, surai, dan ekor
  function drawWalkingHorse(ctx, x, y, phase, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.fillStyle = color;
    ctx.strokeStyle = color;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

    // Ekor melengkung ke kanan
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(19, -11);
    ctx.quadraticCurveTo(25, -13 + Math.sin(phase) * 1.5, 24, -4);
    ctx.stroke();

    // 4 Kaki mengayun bergantian
    const legs = [
      { bx: 5,  ang: Math.sin(phase) * 0.48 },
      { bx: 7,  ang: Math.sin(phase + Math.PI) * 0.48 },
      { bx: 16, ang: Math.sin(phase + Math.PI) * 0.45 },
      { bx: 18, ang: Math.sin(phase) * 0.45 }
    ];
    legs.forEach((leg, i) => {
      ctx.save();
      ctx.translate(leg.bx, -8);
      ctx.rotate(leg.ang);
      ctx.lineWidth = i % 2 === 0 ? 2.1 : 1.7;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(0, 4.5);
      ctx.rotate(Math.max(0, Math.sin(phase + i)) * 0.35);
      ctx.lineTo(0.8, 9.2);
      ctx.stroke();
      ctx.restore();
    });

    // Badan kuda
    ctx.beginPath();
    ctx.ellipse(11.5, -10.5, 8.2, 4.1, 0.05, 0, Math.PI * 2);
    ctx.fill();

    // Leher & kepala menghadap kiri
    const headBob = Math.sin(phase * 2) * 0.6;
    ctx.beginPath();
    ctx.moveTo(6.5, -11);
    ctx.quadraticCurveTo(3.5, -17, 1.5, -20.5 + headBob);
    ctx.lineTo(-2.8, -17.2 + headBob);
    ctx.lineTo(-1.8, -15.2 + headBob);
    ctx.lineTo(2.2, -15.5 + headBob);
    ctx.lineTo(4.5, -9);
    ctx.closePath();
    ctx.fill();

    // Telinga
    ctx.beginPath();
    ctx.moveTo(1.8, -20.2 + headBob);
    ctx.lineTo(2.6, -22.8 + headBob);
    ctx.lineTo(3.5, -19.8 + headBob);
    ctx.closePath();
    ctx.fill();

    ctx.restore();
  }

  // Tangan realistis dengan 5 jari terpisah jelas (untuk Take My Hand & Come W Me)
  function drawDetailedHand(ctx, cx, cy, angle, flipX, gripAmount) {
    ctx.save();
    ctx.translate(cx, cy);
    if (flipX) ctx.scale(-1, 1);
    ctx.rotate(angle);

    // Pergelangan / lengan bawah
    ctx.fillStyle = "#c99a6e";
    ctx.beginPath();
    ctx.roundRect(-28, -4.8, 19, 9.6, 3);
    ctx.fill();

    // Telapak tangan
    ctx.fillStyle = "#dfb388";
    ctx.beginPath();
    ctx.roundRect(-11, -5.5, 12.5, 11, 3.8);
    ctx.fill();

    // Ibu jari (jempol) di sisi atas
    ctx.save();
    ctx.translate(-3.5, -5.0);
    ctx.rotate(-0.48 + gripAmount * 0.35);
    ctx.fillStyle = "#e7bf98";
    ctx.beginPath();
    ctx.roundRect(0, -1.6, 8.2, 3.3, 1.6);
    ctx.fill();
    ctx.restore();

    // 4 Jari utama menjulur ke depan
    const fingerSpecs = [
      { y: -4.0, len: 10.6, w: 2.3 },
      { y: -1.4, len: 11.8, w: 2.4 },
      { y: 1.3,  len: 10.8, w: 2.3 },
      { y: 3.9,  len: 8.8,  w: 2.1 }
    ];
    fingerSpecs.forEach((f, i) => {
      ctx.save();
      ctx.translate(0.6, f.y);
      ctx.rotate(gripAmount * (0.18 + i * 0.04));
      ctx.fillStyle = i % 2 === 0 ? "#edd0b0" : "#dfb388";
      ctx.beginPath();
      ctx.roundRect(0, -f.w / 2, f.len, f.w, f.w / 2);
      ctx.fill();
      ctx.restore();
    });

    ctx.restore();
  }

  // Menggambar seluruh latar/ilustrasi adegan seperti pada video
  function drawSceneArt(artType, now, slideElapsed) {
    if (!artType) return null;

    octx.clearRect(0, 0, cols, rows);
    octx.save();
    octx.scale(1, 1 / ASPECT);
    const w = cols, h = rows * ASPECT;

    if (artType === "wave_ribbon") {
      // Pita gelombang horizontal bergerigi di belakang tulisan "FOR YOU" (detik 27 video)
      const topY = h * 0.34;
      const botY = h * 0.66;
      octx.fillStyle = "#a8a39d";
      octx.beginPath();
      octx.moveTo(0, topY);
      for (let x = 0; x <= w; x += 2) {
        const wy = topY + Math.sin(x * 0.16 + now * 0.014) * 2.2 + Math.cos(x * 0.42 - now * 0.02) * 1.1;
        octx.lineTo(x, wy);
      }
      for (let x = w; x >= 0; x -= 2) {
        const wy = botY + Math.sin(x * 0.16 + now * 0.014 + 0.8) * 2.2 + Math.cos(x * 0.38 - now * 0.02) * 1.1;
        octx.lineTo(x, wy);
      }
      octx.closePath();
      octx.fill();
    } else if (artType === "carriage") {
      // Dua kuda berjalan + kereta kencana Cinderella (detik 30-33 video)
      const scale = Math.min(w / 114, h / 50);
      const phase = now * 0.0085;
      const bounce = Math.sin(phase * 2) * 0.45;

      octx.save();
      octx.translate(w * 0.12, h * 0.89);
      octx.scale(scale, scale);

      drawWalkingHorse(octx, 13, -2.5, phase + Math.PI * 0.75, "#c8c8c8");
      drawWalkingHorse(octx, 4, 0, phase, "#ffffff");

      octx.strokeStyle = "#dddddd";
      octx.lineWidth = 1.3;
      octx.beginPath();
      octx.moveTo(22, -10);
      octx.lineTo(44, -7 + bounce * 0.4);
      octx.stroke();

      octx.save();
      octx.translate(60, bounce * 0.4);

      octx.strokeStyle = "#f2e03d";
      octx.lineWidth = 1.6;
      octx.beginPath();
      octx.moveTo(-17, -4);
      octx.quadraticCurveTo(0, -1, 17, -4);
      octx.stroke();

      octx.fillStyle = "#f5f5f5";
      octx.beginPath();
      octx.ellipse(0, -13, 14.5, 10, 0, 0, Math.PI * 2);
      octx.fill();
      octx.strokeStyle = "#f2e03d";
      octx.lineWidth = 1.4;
      octx.stroke();

      octx.fillStyle = "#f2e03d";
      octx.beginPath();
      octx.moveTo(-4, -22.5);
      octx.lineTo(0, -28.5);
      octx.lineTo(4, -22.5);
      octx.closePath();
      octx.fill();
      octx.fillRect(-1.2, -31, 2.4, 3);

      octx.fillStyle = "#9e2d56";
      octx.beginPath();
      octx.ellipse(0, -13.2, 6.2, 5.8, 0, 0, Math.PI * 2);
      octx.fill();

      octx.fillStyle = "#ffb6c1";
      octx.beginPath();
      octx.arc(-1.2, -13.8, 1.5, 0, Math.PI * 2);
      octx.arc(1.2, -13.8, 1.5, 0, Math.PI * 2);
      octx.lineTo(0, -11.2);
      octx.closePath();
      octx.fill();

      [-9.5, 9.5].forEach(rx => {
        const ry = -4.5, rr = 4.5;
        octx.strokeStyle = "#ffffff";
        octx.lineWidth = 1.7;
        octx.beginPath();
        octx.arc(rx, ry, rr, 0, Math.PI * 2);
        octx.stroke();
        octx.lineWidth = 1.1;
        for (let sp = 0; sp < 4; sp++) {
          const a = -phase * 0.7 + (sp * Math.PI) / 4;
          octx.beginPath();
          octx.moveTo(rx + Math.cos(a) * rr, ry + Math.sin(a) * rr);
          octx.lineTo(rx - Math.cos(a) * rr, ry - Math.sin(a) * rr);
          octx.stroke();
        }
      });

      octx.restore();
      octx.restore();
    } else if (artType === "hands_reach") {
      // Take My Hand: tangan kiri menjulur masuk dari kiri bawah (detik 41-42 video)
      const scale = Math.min(w / 100, h / 46);
      const prog = Math.min(1, slideElapsed / 0.8);
      const ease = 1 - Math.pow(1 - prog, 3);
      octx.save();
      octx.translate(w * (0.06 + ease * 0.26), h * (0.72 - ease * 0.10));
      octx.scale(scale * 1.45, scale * 1.45);
      drawDetailedHand(octx, 0, 0, -0.18, false, 0.05);
      octx.restore();
    } else if (artType === "hands_hold") {
      // Come W Me: tangan kiri & kanan bersalaman di tengah (detik 42-43 video)
      const scale = Math.min(w / 100, h / 46);
      const prog = Math.min(1, slideElapsed / 0.45);
      const ease = 1 - Math.pow(1 - prog, 3);
      const grip = Math.min(1, Math.max(0, (slideElapsed - 0.2) / 0.35));
      const shakeY = Math.sin(now * 0.012) * 0.8 * grip;

      octx.save();
      octx.translate(w * 0.50, h * 0.53 + shakeY);
      octx.scale(scale * 1.45, scale * 1.45);
      drawDetailedHand(octx, -8 - (1 - ease) * 18, 2.5, -0.15, false, grip * 0.85);
      drawDetailedHand(octx, 8 + (1 - ease) * 18, -2.5, -0.18, true, grip * 0.85);
      octx.restore();
    } else if (artType === "hands_release") {
      // Transisi kedua tangan berpisah melepas genggaman (detik 44 video)
      const scale = Math.min(w / 100, h / 46);
      const sep = Math.min(1, slideElapsed / 0.55);
      octx.save();
      octx.translate(w * 0.50, h * 0.53);
      octx.scale(scale * 1.45, scale * 1.45);
      drawDetailedHand(octx, -10 - sep * 22, 3.0 + sep * 4, -0.15, false, 0.1);
      drawDetailedHand(octx, 10 + sep * 22, -3.0 - sep * 4, -0.18, true, 0.1);
      octx.restore();
    } else if (artType === "door_open") {
      // Pintu kayu bertekstur panel + gagang pintu terbuka menyingkap "ROOM" (detik 45-47 video)
      const open = Math.min(1, slideElapsed / 1.5);
      const doorW = (w * 0.38) * (1 - open * 0.85);
      const leftX = w * 0.12;
      const rightX = w * 0.88 - doorW;

      if (doorW > 1) {
        // Daun pintu kiri & kanan warna cokelat keemasan
        octx.fillStyle = "#8a6842";
        octx.fillRect(leftX, h * 0.04, doorW, h * 0.92);
        octx.fillRect(rightX, h * 0.04, doorW, h * 0.92);

        // Tekstur panel vertikal kayu di dalam pintu
        octx.strokeStyle = "#b58d5e";
        octx.lineWidth = 1.2;
        if (doorW > 8) {
          octx.strokeRect(leftX + 3, h * 0.10, doorW - 6, h * 0.36);
          octx.strokeRect(leftX + 3, h * 0.54, doorW - 6, h * 0.36);
          octx.strokeRect(rightX + 3, h * 0.10, doorW - 6, h * 0.36);
          octx.strokeRect(rightX + 3, h * 0.54, doorW - 6, h * 0.36);
        }

        // Gagang pintu melengkung + tuas di tengah pertemuan pintu
        octx.strokeStyle = "#e8d2a6";
        octx.fillStyle = "#e8d2a6";
        octx.lineWidth = 1.8;
        if (doorW > 5) {
          // Gagang kiri
          octx.fillRect(leftX + doorW - 7, h * 0.46, 5.5, 2.2);
          // Gagang kanan + lengkung pegangan
          octx.fillRect(rightX + 1.5, h * 0.46, 5.5, 2.2);
          octx.beginPath();
          octx.arc(rightX + 3.5, h * 0.54, 4.2, -Math.PI * 0.5, Math.PI * 0.5);
          octx.stroke();
        }
      }
    } else if (artType === "dome_spin") {
      // Kubah/lingkaran arsitektur berbingkai putih & segmen hitam berputar di detik 48-50 video
      const cx = w * 0.50, cy = h * 0.50;
      const r = Math.min(w, h) * 0.42;

      // Bingkai kotak terang di sekeliling lingkaran seperti di video
      octx.fillStyle = "#dcdcdc";
      octx.fillRect(cx - r * 1.15, cy - r * 1.15, r * 2.3, r * 2.3);

      // Lubang lingkaran dalam
      octx.fillStyle = "#181818";
      octx.beginPath();
      octx.arc(cx, cy, r * 0.92, 0, Math.PI * 2);
      octx.fill();

      // Jari-jari & lengkungan berputar
      const rot = now * 0.0022;
      octx.strokeStyle = "#f0f0f0";
      octx.lineWidth = 1.6;
      for (let k = 0; k < 12; k++) {
        const a = rot + (k * Math.PI * 2) / 12;
        octx.beginPath();
        octx.moveTo(cx + Math.cos(a) * r * 0.45, cy + Math.sin(a) * r * 0.45);
        octx.lineTo(cx + Math.cos(a) * r * 0.92, cy + Math.sin(a) * r * 0.92);
        octx.stroke();
      }

      // Lengkungan segmen hitam di sisi kanan lingkaran
      octx.fillStyle = "#080808";
      for (let s = -3; s <= 3; s++) {
        const a = s * 0.26 + Math.sin(rot) * 0.2;
        octx.beginPath();
        octx.arc(cx + Math.cos(a) * r * 0.68, cy + Math.sin(a) * r * 0.68, r * 0.14, 0, Math.PI * 2);
        octx.fill();
      }

      // Lingkaran inti di tengah dengan aksen merah muda lembut
      octx.fillStyle = "#8c7b75";
      octx.beginPath();
      octx.arc(cx, cy, r * 0.44, 0, Math.PI * 2);
      octx.fill();

      octx.fillStyle = "#b55d6d";
      octx.beginPath();
      octx.arc(cx + r * 0.04, cy + r * 0.05, r * 0.17, 0, Math.PI * 2);
      octx.fill();
    }

    octx.restore();
    const d = octx.getImageData(0, 0, cols, rows).data;
    const val = new Float32Array(cols * rows);
    const colStr = new Array(cols * rows);
    for (let i = 0; i < val.length; i++) {
      const a = d[i * 4 + 3];
      val[i] = Math.min(1, (a / 255) * 1.2);
      if (a > 15) colStr[i] = `rgb(${d[i * 4]},${d[i * 4 + 1]},${d[i * 4 + 2]})`;
    }
    return { val, colStr };
  }

  $("toggle").addEventListener("click", () => panel.classList.toggle("hidden"));
  $("playSim").addEventListener("click", () => {
    audio.pause();
    mode = "sim";
    simStart = performance.now();
    currentIdx = -2;
    panel.classList.add("hidden");
  });
  $("file").addEventListener("change", e => {
    const f = e.target.files[0];
    if (!f) return;
    audio.src = URL.createObjectURL(f);
    statusEl.textContent = "Audio siap: " + f.name;
  });
  $("playAudio").addEventListener("click", () => {
    if (!audio.src) {
      statusEl.textContent = "Pilih file audio dulu, atau gunakan Putar Simulasi.";
      return;
    }
    mode = "audio";
    audio.currentTime = 0;
    audio.play();
    currentIdx = -2;
    panel.classList.add("hidden");
  });

  canvas.addEventListener("pointerdown", () => {
    if (mode === "sim") simStart = performance.now();
    else { audio.currentTime = 0; audio.play(); }
    currentIdx = -2;
  });

  function frame(now) {
    const elapsed = getElapsed();
    const idx = getSlideIndex(elapsed);
    const slide = TIMELINE[idx];

    if (idx !== currentIdx) {
      currentIdx = idx;
      slideStart = now;
      cachedText = buildTextGrid(slide);
    }

    const slideElapsed = (now - slideStart) / 1000;
    const artGrid = drawSceneArt(slide.art, now, slideElapsed);

    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.font = `700 ${ch * 0.96}px monospace`;
    ctx.textBaseline = "top";

    // Render latar / animasi adegan ASCII terlebih dahulu
    if (artGrid) {
      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const i = y * cols + x;
          const v = artGrid.val[i];
          if (v < 0.14) continue;
          ctx.fillStyle = artGrid.colStr[i];
          const c = RAMP[Math.min(RAMP.length - 1, Math.floor(v * RAMP.length))];
          ctx.fillText(c, x * cw, y * ch);
        }
      }
    }

    // Render teks lirik ASCII dengan efek transisi sesuai adegan di video
    if (cachedText) {
      const isPinkFlash = slide.fx === "pink_flash" && slideElapsed < 0.35;
      const isRedPulse  = slide.fx === "red_pulse" && slideElapsed > 0.35;
      const blurJitter  = (slide.fx === "pink_flash" && slideElapsed < 0.25) ? (Math.random() - 0.5) * cw * 1.4 : 0;

      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const i = y * cols + x;
          const v = cachedText.val[i];
          if (v < 0.14) continue;

          let color = cachedText.colStr[i];
          if (isPinkFlash) color = "#e888b8";
          else if (isRedPulse) color = "#e05a5a";

          ctx.fillStyle = color;
          ctx.shadowColor = color;
          ctx.shadowBlur = (isPinkFlash || isRedPulse) ? 8 : 3;

          const c = RAMP[Math.min(RAMP.length - 1, Math.floor(v * (RAMP.length - 1)) + 1)];
          ctx.fillText(c, x * cw + blurJitter, y * ch);
        }
      }
      ctx.shadowBlur = 0;
    }

    hud.textContent = `Tempo: ${elapsed.toFixed(1)}s • Ketuk layar untuk ulang • Klik Panel untuk audio`;
    requestAnimationFrame(frame);
  }

  requestAnimationFrame(frame);
})();
