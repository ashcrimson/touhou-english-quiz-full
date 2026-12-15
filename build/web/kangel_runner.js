
(() => {
    "use strict";

    const panel = document.getElementById("boot-panel");
    const overlay = document.getElementById("boot-overlay");
    const footer = panel && panel.querySelector(".boot-footer");

    if (!panel || !overlay || !footer) return;

    // Dimensiones internas del juego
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
        background: url("background.png") center center / cover no-repeat;
        border: 0;
        touch-action: none;
        cursor: pointer;
    `;

    panel.style.pointerEvents = "none";
    panel.style.zIndex = "1";
    canvas.style.pointerEvents = "auto";
    overlay.insertBefore(canvas, panel);

    // Motor compartido: sirve tanto para Worker como para Safari.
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

            // Sombra para dar la impresión de que la Yukkuri está flotando.
            ctx.fillStyle = "rgba(20, 12, 35, 0.22)";
            ctx.beginPath();
            ctx.ellipse(
                x + 25,
                GROUND - 2,
                23,
                4,
                0,
                0,
                Math.PI * 2
            );
            ctx.fill();

            // Cabello negro: silueta redonda y mechones laterales.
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

            // Cara redonda estilo Yukkuri.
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

            // Ojos y pequeños brillos.
            ctx.fillStyle = "#241b2b";
            ctx.beginPath();
            ctx.ellipse(
                x + 16, y + 34, 2.8, 4.2,
                0, 0, Math.PI * 2
            );
            ctx.ellipse(
                x + 34, y + 34, 2.8, 4.2,
                0, 0, Math.PI * 2
            );
            ctx.fill();

            ctx.fillStyle = "#ffffff";
            ctx.fillRect(x + 15, y + 32, 1.5, 1.5);
            ctx.fillRect(x + 33, y + 32, 1.5, 1.5);

            // Mejillas rosadas.
            ctx.fillStyle = "rgba(244, 112, 132, 0.48)";
            ctx.beginPath();
            ctx.ellipse(
                x + 10, y + 42, 5, 2.5,
                0, 0, Math.PI * 2
            );
            ctx.ellipse(
                x + 40, y + 42, 5, 2.5,
                0, 0, Math.PI * 2
            );
            ctx.fill();

            // Sonrisa.
            ctx.strokeStyle = "#9c4c58";
            ctx.lineWidth = 1.8;
            ctx.beginPath();
            ctx.arc(
                x + 25, y + 41, 4,
                0.2, Math.PI - 0.2
            );
            ctx.stroke();

            // Gran lazo rojo de Reimu.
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
        // OBSTÁCULOS
        // ======================================

        function drawObstacle(obstacle) {
            ctx.fillStyle = "#b85bff";
            ctx.fillRect(
                obstacle.x,
                GROUND - OBSTACLE_H,
                OBSTACLE_W,
                OBSTACLE_H
            );

            ctx.fillStyle = "#f5d4ff";
            ctx.fillRect(
                obstacle.x + 8,
                GROUND - OBSTACLE_H + 10,
                8,
                10
            );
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

            // Fondo transparente: permite ver la imagen CSS del Canvas.
            ctx.fillStyle = "rgba(255, 40, 145, 0.035)";
            ctx.fillRect(0, 0, WIDTH, HEIGHT);

            // Estrellas decorativas.
            ctx.fillStyle = "#ff9dce";

            for (let i = 0; i < 25; i++) {
                const x = (i * 83 + state.score * 12) % WIDTH;
                const y = 25 + (i * 37) % 190;

                ctx.fillRect(x, y, 4, 4);
            }

            // Suelo.
            ctx.strokeStyle = "rgba(255, 100, 180, 0.75)";
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.moveTo(0, GROUND);
            ctx.lineTo(WIDTH, GROUND);
            ctx.stroke();

            // Personaje y obstáculos.
            drawPlayer();

            for (const obstacle of state.obstacles) {
                drawObstacle(obstacle);
            }

            // Puntuación.
            ctx.fillStyle = "#ffd4e9";
            ctx.font = "bold 22px monospace";
            ctx.textAlign = "right";

            ctx.fillText(
                "SCORE: " + Math.floor(state.score),
                WIDTH - 25,
                35
            );

            // Game Over.
            if (state.gameOver) {
                ctx.fillStyle = "rgba(12, 5, 15, 0.82)";
                ctx.fillRect(0, 0, WIDTH, HEIGHT);

                ctx.textAlign = "center";
                ctx.fillStyle = "#ff75b9";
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
                ctx.fillStyle = "#eeb9d4";
                ctx.font = "bold 17px monospace";
                ctx.fillText(
                    "TAP OR PRESS SPACE TO JUMP!",
                    WIDTH / 2,
                    65
                );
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

    // Detectar compatibilidad con Web Worker y OffscreenCanvas.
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

    // Alternativa para Safari antiguo.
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
