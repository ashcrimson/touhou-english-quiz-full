
(() => {
    "use strict";

    const panel = document.getElementById("boot-panel");
    const overlay = document.getElementById("boot-overlay");
    const footer = panel && panel.querySelector(".boot-footer");

    if (!panel || !overlay || !footer) return;

    const WIDTH = 800;
    const HEIGHT = 320;
    const GROUND = 265;

    const canvas = document.createElement("canvas");
    canvas.id = "kangel-runner";
    canvas.width = WIDTH;
    canvas.height = HEIGHT;
    canvas.setAttribute("aria-label", "Yukkuri Reimu runner");

    canvas.style.cssText = `
        position: fixed;
        inset: 0;
        z-index: 0;
        display: block;
        width: 100vw;
        height: 100vh;
        margin: 0;
        background: #55b9f5;
        border: 0;
        touch-action: none;
        cursor: pointer;
    `;

    panel.style.pointerEvents = "none";
    panel.style.zIndex = "1";
    canvas.style.pointerEvents = "auto";
    overlay.insertBefore(canvas, panel);

    function runnerEngine(workerMode, mainCanvas, gameWidth, gameHeight, groundY) {
        const WIDTH = gameWidth || 800;
        const HEIGHT = gameHeight || 320;
        const GROUND = groundY || 265;

        function createState() {
            return {
                playerY: GROUND - 64,
                velocity: 0,
                jumping: false,
                obstacles: [],
                score: 0,
                spawn: 0,
                gameOver: false,
                lastTime: 0,
                animationId: null
            };
        }

        let ctx = null;
        let state = createState();
        let running = false;

        const PLAYER_X = 95;
        const PLAYER_W = 50;
        const PLAYER_H = 64;
        const OBSTACLE_W = 30;
        const OBSTACLE_H = 46;

        function restart() {
            state.playerY = GROUND - PLAYER_H;
            state.velocity = 0;
            state.jumping = false;
            state.obstacles = [];
            state.score = 0;
            state.spawn = 0;
            state.gameOver = false;
        }

        function jump() {
            if (state.gameOver) {
                restart();
                return;
            }

            if (!state.jumping) {
                state.velocity = -13;
                state.jumping = true;
            }
        }

        // ======================================
        // YUKKURI REIMU
        // ======================================

        function drawPlayer() {
            const x = PLAYER_X;
            const y = state.playerY;

            ctx.save();

            // Sombra.
            ctx.fillStyle = "rgba(20, 12, 35, 0.22)";
            ctx.beginPath();
            ctx.ellipse(
                x + 25, GROUND - 2,
                23, 4, 0, 0, Math.PI * 2
            );
            ctx.fill();

            // Cabello negro.
            ctx.fillStyle = "#211b2b";
            ctx.beginPath();
            ctx.arc(x + 25, y + 32, 27, 0, Math.PI * 2);
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(x + 5, y + 29);
            ctx.lineTo(x - 1, y + 49);
            ctx.lineTo(x + 11, y + 54);
            ctx.lineTo(x + 14, y + 39);
            ctx.closePath();
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(x + 45, y + 29);
            ctx.lineTo(x + 51, y + 49);
            ctx.lineTo(x + 39, y + 54);
            ctx.lineTo(x + 36, y + 39);
            ctx.closePath();
            ctx.fill();

            // Cara.
            ctx.fillStyle = "#ffe2cf";
            ctx.beginPath();
            ctx.arc(x + 25, y + 32, 23, 0, Math.PI * 2);
            ctx.fill();

            // Flequillo.
            ctx.fillStyle = "#211b2b";
            ctx.beginPath();
            ctx.moveTo(x + 3, y + 24);
            ctx.quadraticCurveTo(x + 7, y + 2, x + 27, y + 7);
            ctx.quadraticCurveTo(x + 45, y + 5, x + 48, y + 25);
            ctx.lineTo(x + 39, y + 21);
            ctx.lineTo(x + 32, y + 29);
            ctx.lineTo(x + 25, y + 21);
            ctx.lineTo(x + 16, y + 29);
            ctx.closePath();
            ctx.fill();

            // Ojos.
            ctx.fillStyle = "#241b2b";
            ctx.beginPath();
            ctx.ellipse(x + 16, y + 34, 2.8, 4.2, 0, 0, Math.PI * 2);
            ctx.ellipse(x + 34, y + 34, 2.8, 4.2, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#ffffff";
            ctx.fillRect(x + 15, y + 32, 1.5, 1.5);
            ctx.fillRect(x + 33, y + 32, 1.5, 1.5);

            // Mejillas.
            ctx.fillStyle = "rgba(244, 112, 132, 0.48)";
            ctx.beginPath();
            ctx.ellipse(x + 10, y + 42, 5, 2.5, 0, 0, Math.PI * 2);
            ctx.ellipse(x + 40, y + 42, 5, 2.5, 0, 0, Math.PI * 2);
            ctx.fill();

            // Sonrisa.
            ctx.strokeStyle = "#9c4c58";
            ctx.lineWidth = 1.8;
            ctx.beginPath();
            ctx.arc(x + 25, y + 41, 4, 0.2, Math.PI - 0.2);
            ctx.stroke();

            // Lazo rojo.
            ctx.fillStyle = "#c91f38";
            ctx.beginPath();
            ctx.moveTo(x + 28, y + 12);
            ctx.lineTo(x + 42, y - 1);
            ctx.lineTo(x + 43, y + 14);
            ctx.lineTo(x + 31, y + 19);
            ctx.closePath();
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(x + 23, y + 12);
            ctx.lineTo(x + 8, y - 1);
            ctx.lineTo(x + 9, y + 15);
            ctx.lineTo(x + 22, y + 19);
            ctx.closePath();
            ctx.fill();

            ctx.fillStyle = "#f4d6dc";
            ctx.beginPath();
            ctx.arc(x + 26, y + 14, 4, 0, Math.PI * 2);
            ctx.fill();

            ctx.strokeStyle = "#f8dce2";
            ctx.lineWidth = 1.5;
            ctx.beginPath();
            ctx.moveTo(x + 11, y + 3);
            ctx.lineTo(x + 19, y + 12);
            ctx.moveTo(x + 40, y + 3);
            ctx.lineTo(x + 32, y + 12);
            ctx.stroke();

            ctx.restore();
        }

        // ======================================
        // ESCENARIO: SANTUARIO HAKUREI
        // ======================================

        function drawCloud(x, y, scale = 1) {
            ctx.save();
            ctx.translate(x, y);
            ctx.scale(scale, scale);

            ctx.fillStyle = "rgba(255, 255, 255, 0.88)";
            ctx.beginPath();
            ctx.arc(0, 8, 13, 0, Math.PI * 2);
            ctx.arc(15, 0, 17, 0, Math.PI * 2);
            ctx.arc(31, 8, 13, 0, Math.PI * 2);
            ctx.arc(17, 12, 13, 0, Math.PI * 2);
            ctx.fill();

            ctx.restore();
        }

        function drawMountain(x, baseY, width, height, color) {
            ctx.fillStyle = color;
            ctx.beginPath();
            ctx.moveTo(x, baseY);
            ctx.lineTo(x + width * 0.5, baseY - height);
            ctx.lineTo(x + width, baseY);
            ctx.closePath();
            ctx.fill();
        }

        function drawBackground() {
            // Cielo.
            const sky = ctx.createLinearGradient(0, 0, 0, GROUND);
            sky.addColorStop(0, "#55b9f5");
            sky.addColorStop(1, "#c5edff");

            ctx.fillStyle = sky;
            ctx.fillRect(0, 0, WIDTH, GROUND);

            // Montañas.
            drawMountain(-80, 230, 300, 125, "#86bd9a");
            drawMountain(100, 230, 310, 155, "#6fa989");
            drawMountain(340, 230, 290, 125, "#83b998");
            drawMountain(560, 230, 320, 155, "#659c7b");

            // Nubes en movimiento.
            const cloudOffset = (state.score * 2) % (WIDTH + 100);

            drawCloud(80 - cloudOffset * 0.25, 55, 1.1);
            drawCloud(390 - cloudOffset * 0.25, 90, 0.8);
            drawCloud(690 - cloudOffset * 0.25, 45, 1.2);

            // Vegetación distante.
            ctx.fillStyle = "#397d58";
            ctx.fillRect(0, 220, WIDTH, 45);

            // Árboles.
            for (let i = 0; i < 10; i++) {
                const x = i * 100 + 20;

                ctx.fillStyle = "#76523c";
                ctx.fillRect(x + 10, 185, 8, 50);

                ctx.fillStyle = "#347e4d";
                ctx.beginPath();
                ctx.arc(x + 14, 182, 24, 0, Math.PI * 2);
                ctx.fill();

                ctx.fillStyle = "#4e9c60";
                ctx.beginPath();
                ctx.arc(x + 2, 172, 14, 0, Math.PI * 2);
                ctx.fill();
            }

            // Santuario Hakurei.
            ctx.save();
            ctx.translate(525, 0);

            // Escalones.
            ctx.fillStyle = "#aaa5a0";
            ctx.fillRect(35, 224, 210, 7);
            ctx.fillRect(20, 231, 240, 7);

            // Edificio.
            ctx.fillStyle = "#f2e8d5";
            ctx.fillRect(75, 145, 135, 75);

            // Paredes.
            ctx.fillStyle = "#d9c9ae";
            ctx.fillRect(75, 145, 12, 75);
            ctx.fillRect(198, 145, 12, 75);

            // Estructura roja.
            ctx.fillStyle = "#a72c32";
            ctx.fillRect(65, 140, 155, 10);
            ctx.fillRect(65, 155, 10, 65);
            ctx.fillRect(210, 155, 10, 65);

            // Puerta.
            ctx.fillStyle = "#6f292c";
            ctx.fillRect(125, 170, 38, 50);

            // Ventanas.
            ctx.fillStyle = "#a72c32";
            ctx.fillRect(91, 165, 23, 29);
            ctx.fillRect(176, 165, 23, 29);

            ctx.fillStyle = "#fff2d8";
            ctx.fillRect(95, 169, 15, 21);
            ctx.fillRect(180, 169, 15, 21);

            // Techo.
            ctx.fillStyle = "#363b4a";
            ctx.beginPath();
            ctx.moveTo(48, 145);
            ctx.lineTo(115, 105);
            ctx.lineTo(180, 105);
            ctx.lineTo(240, 145);
            ctx.lineTo(220, 145);
            ctx.lineTo(178, 120);
            ctx.lineTo(116, 120);
            ctx.lineTo(67, 145);
            ctx.closePath();
            ctx.fill();

            // Borde del techo.
            ctx.strokeStyle = "#a72c32";
            ctx.lineWidth = 5;
            ctx.beginPath();
            ctx.moveTo(48, 145);
            ctx.lineTo(115, 105);
            ctx.lineTo(180, 105);
            ctx.lineTo(240, 145);
            ctx.stroke();

            // Torii.
            ctx.fillStyle = "#bd303b";
            ctx.fillRect(15, 175, 8, 60);
            ctx.fillRect(53, 175, 8, 60);
            ctx.fillRect(8, 168, 60, 9);
            ctx.fillRect(3, 164, 70, 5);

            ctx.restore();

            // Camino de piedra.
            ctx.fillStyle = "#c8bba8";
            ctx.fillRect(0, 235, WIDTH, GROUND - 235);

            ctx.strokeStyle = "rgba(105, 94, 84, 0.25)";
            ctx.lineWidth = 1;

            for (let i = 0; i < WIDTH; i += 55) {
                ctx.beginPath();
                ctx.moveTo(i, 244);
                ctx.lineTo(i + 35, 244);
                ctx.moveTo(i + 15, 255);
                ctx.lineTo(i + 48, 255);
                ctx.stroke();
            }

            // Hierba en primer plano.
            ctx.fillStyle = "#4b9a55";
            ctx.fillRect(0, GROUND - 5, WIDTH, 5);

            ctx.fillStyle = "#83c75f";
            for (let i = 0; i < WIDTH; i += 18) {
                ctx.fillRect(i, GROUND - 7, 3, 4);
            }
        }

        // ======================================
        // OBSTÁCULOS: OFUDA
        // ======================================

        function drawObstacle(obstacle) {
            const x = obstacle.x;
            const y = GROUND - OBSTACLE_H;

            // Sombra.
            ctx.fillStyle = "rgba(40, 30, 30, 0.2)";
            ctx.fillRect(x - 3, GROUND - 3, OBSTACLE_W + 6, 5);

            // Amuleto.
            ctx.fillStyle = "#fff4df";
            ctx.fillRect(x + 4, y, 22, OBSTACLE_H);

            // Borde rojo.
            ctx.strokeStyle = "#b52b37";
            ctx.lineWidth = 2;
            ctx.strokeRect(x + 4, y, 22, OBSTACLE_H);

            // Símbolos.
            ctx.fillStyle = "#c42b3c";
            ctx.fillRect(x + 9, y + 9, 12, 4);
            ctx.fillRect(x + 12, y + 19, 6, 5);
            ctx.fillRect(x + 9, y + 31, 12, 3);
        }

        // ======================================
        // ACTUALIZAR JUEGO
        // ======================================

        function update(delta) {
            if (state.gameOver) return;

            const factor = delta / 16.67;

            // Movimiento de Reimu.
            state.velocity += 0.55 * factor;
            state.playerY += state.velocity * factor;

            if (state.playerY >= GROUND - PLAYER_H) {
                state.playerY = GROUND - PLAYER_H;
                state.velocity = 0;
                state.jumping = false;
            }

            // Aparición de obstáculos.
            state.spawn += delta;

            if (state.spawn > 1500) {
                state.obstacles.push({ x: WIDTH });
                state.spawn = 0;
            }

            // Movimiento y colisiones.
            for (const obstacle of state.obstacles) {
                obstacle.x -= 4 * factor;

                const hit =
                    PLAYER_X + PLAYER_W - 8 > obstacle.x &&
                    PLAYER_X + 8 < obstacle.x + OBSTACLE_W &&
                    state.playerY + PLAYER_H - 5 >
                    GROUND - OBSTACLE_H;

                if (hit) {
                    state.gameOver = true;
                }
            }

            state.obstacles = state.obstacles.filter(
                obstacle => obstacle.x > -OBSTACLE_W
            );

            state.score += factor * 0.12;
        }

        // ======================================
        // DIBUJAR TODO
        // ======================================

        function draw() {
            ctx.clearRect(0, 0, WIDTH, HEIGHT);

            drawBackground();

            drawPlayer();

            for (const obstacle of state.obstacles) {
                drawObstacle(obstacle);
            }

            // Puntuación.
            ctx.fillStyle = "#ffffff";
            ctx.font = "bold 22px monospace";
            ctx.textAlign = "right";
            ctx.shadowColor = "#284c75";
            ctx.shadowBlur = 4;

            ctx.fillText(
                "SCORE: " + Math.floor(state.score),
                WIDTH - 25,
                35
            );

            ctx.shadowBlur = 0;

            // Game Over.
            if (state.gameOver) {
                ctx.fillStyle = "rgba(20, 25, 40, 0.82)";
                ctx.fillRect(0, 0, WIDTH, HEIGHT);

                ctx.textAlign = "center";
                ctx.fillStyle = "#ff777e";
                ctx.font = "bold 36px monospace";

                ctx.fillText(
                    "GAME OVER!",
                    WIDTH / 2,
                    135
                );

                ctx.fillStyle = "#ffffff";
                ctx.font = "bold 18px monospace";

                ctx.fillText(
                    "TAP OR PRESS SPACE TO RETRY",
                    WIDTH / 2,
                    175
                );

            } else if (state.score < 5) {
                ctx.textAlign = "center";
                ctx.fillStyle = "#ffffff";
                ctx.font = "bold 17px monospace";
                ctx.shadowColor = "#284c75";
                ctx.shadowBlur = 4;

                ctx.fillText(
                    "TAP OR PRESS SPACE TO JUMP!",
                    WIDTH / 2,
                    65
                );

                ctx.shadowBlur = 0;
            }
        }

        // ======================================
        // BUCLE PRINCIPAL
        // ======================================

        function frame(now) {
            if (!running) return;

            if (
                !workerMode &&
                overlay.classList.contains("boot-hidden")
            ) {
                running = false;
                cancelAnimationFrame(state.animationId);
                return;
            }

            const delta = state.lastTime
                ? Math.min(now - state.lastTime, 40)
                : 16.67;

            state.lastTime = now;

            update(delta);
            draw();

            if (workerMode) {
                state.animationId = setTimeout(
                    () => frame(performance.now()),
                    33
                );
            } else {
                state.animationId = requestAnimationFrame(frame);
            }
        }

        function start(canvasElement) {
            ctx = canvasElement.getContext("2d");

            if (!ctx) return;

            running = true;
            state.lastTime = performance.now();
            frame(state.lastTime);
        }

        if (workerMode) {
            self.onmessage = event => {
                if (event.data.type === "init") {
                    start(event.data.canvas);
                } else if (event.data.type === "jump") {
                    jump();
                } else if (event.data.type === "stop") {
                    running = false;
                    clearTimeout(state.animationId);
                    self.close();
                }
            };

            return;
        }

        start(mainCanvas);
        return jump;
    }

    // ======================================
    // WEB WORKER / SAFARI
    // ======================================

    const canUseWorker =
        typeof Worker !== "undefined" &&
        typeof OffscreenCanvas !== "undefined" &&
        typeof canvas.transferControlToOffscreen === "function";

    let worker = null;
    let fallbackJump = null;

    if (canUseWorker) {
        try {
            const workerSource =
                `(${runnerEngine.toString()})(true, null, ${WIDTH}, ${HEIGHT}, ${GROUND});`;

            const blob = new Blob(
                [workerSource],
                { type: "application/javascript" }
            );

            const workerURL = URL.createObjectURL(blob);
            worker = new Worker(workerURL);

            const offscreen = canvas.transferControlToOffscreen();

            worker.postMessage(
                { type: "init", canvas: offscreen },
                [offscreen]
            );

            URL.revokeObjectURL(workerURL);

        } catch (error) {
            console.warn(
                "Touhou Runner: Worker no disponible, usando Canvas normal.",
                error
            );

            if (worker) {
                worker.terminate();
                worker = null;
            }
        }
    }

    if (!worker) {
        fallbackJump = runnerEngine(false, canvas);
    }

    function jump() {
        if (worker) {
            worker.postMessage({ type: "jump" });
        } else if (fallbackJump) {
            fallbackJump();
        }
    }

    // Controles táctiles.
    canvas.addEventListener("pointerdown", event => {
        event.preventDefault();
        jump();
    }, { passive: false });

    // Controles de teclado.
    window.addEventListener("keydown", event => {
        if (
            !overlay.classList.contains("boot-hidden") &&
            (event.code === "Space" || event.code === "ArrowUp")
        ) {
            event.preventDefault();
            jump();
        }
    });

    // Detener el minijuego al desaparecer la pantalla de carga.
    const observer = new MutationObserver(() => {
        if (
            document.hidden ||
            overlay.classList.contains("boot-hidden")
        ) {
            if (worker) {
                worker.postMessage({ type: "stop" });
            }

            observer.disconnect();
        }
    });

    observer.observe(overlay, {
        attributes: true,
        attributeFilter: ["class"]
    });

})();
