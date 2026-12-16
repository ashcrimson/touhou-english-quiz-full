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

    canvas.setAttribute("aria-label", "Reimu Hakurei runner");

    canvas.style.cssText = `
        position: fixed;
        inset: 0;
        z-index: 0;
        display: block;
        width: 100vw;
        height: 100vh;
        margin: 0;
        background: transparent;
        border: 0;
        touch-action: none;
        cursor: pointer;
    `;

    panel.style.pointerEvents = "none";
    panel.style.zIndex = "1";
    canvas.style.pointerEvents = "auto";
    overlay.insertBefore(canvas, panel);

    // Las imágenes están junto a index.html en build/web.
    // Se envían como URLs absolutas para que también funcionen dentro del Worker.
    const backgroundUrl = new URL("background.png", document.baseURI).href;
    const reimuUrl = new URL("reimu.png", document.baseURI).href;
    const enemyUrl = new URL("enemy.png", document.baseURI).href;

    // Motor compartido: sirve tanto para Worker como para Safari.
    function runnerEngine(workerMode, mainCanvas, gameWidth, gameHeight, groundY,
                          backgroundSrc, reimuSrc, enemySrc) {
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
        let backgroundImage = null;
        let reimuImage = null;
        let enemyImage = null;

        const PLAYER_X = 95;
        const PLAYER_W = 54;
        const PLAYER_H = 72;
        const SPRITE_W = 76;
        const SPRITE_H = 82;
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

        function drawPlayer() {
            const x = PLAYER_X;
            const y = state.playerY;

            // Sombra bajo Reimu.
            ctx.fillStyle = "rgba(20, 12, 35, 0.28)";
            ctx.beginPath();
            ctx.ellipse(x + PLAYER_W / 2, GROUND - 2, 25, 5, 0, 0, Math.PI * 2);
            ctx.fill();

            // Sprite PNG con transparencia.
            if (reimuImage) {
                ctx.imageSmoothingEnabled = false;
                ctx.drawImage(
                    reimuImage,
                    x - 11,
                    y - 7,
                    SPRITE_W,
                    SPRITE_H
                );
            }
        }

        function drawObstacle(obstacle) {
            // Dibujar el enemigo en lugar del rectángulo morado.
            // La hitbox conserva las dimensiones originales.
            if (enemyImage) {
                const enemyWidth = 58;
                const enemyHeight = 58;

                ctx.imageSmoothingEnabled = false;

                ctx.drawImage(
                    enemyImage,
                    obstacle.x - (enemyWidth - OBSTACLE_W) / 2,
                    GROUND - enemyHeight,
                    enemyWidth,
                    enemyHeight
                );
            } else {
                // Respaldo por si enemy.png no logra cargarse.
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
        }

        function update(delta) {
            if (state.gameOver) return;

            const factor = delta / 16.67;

            // Movimiento de Reimu
            state.velocity += 0.55 * factor;
            state.playerY += state.velocity * factor;

            if (state.playerY >= GROUND - PLAYER_H) {
                state.playerY = GROUND - PLAYER_H;
                state.velocity = 0;
                state.jumping = false;
            }

            // Aparición de obstáculos
            state.spawn += delta;

            if (state.spawn > 1500) {
                state.obstacles.push({ x: WIDTH });
                state.spawn = 0;
            }

            // Movimiento y colisiones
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

        function draw() {
            ctx.clearRect(0, 0, WIDTH, HEIGHT);

            // Fondo del templo Hakurei.
            if (backgroundImage) {
                const scale = Math.max(
                    WIDTH / backgroundImage.width,
                    HEIGHT / backgroundImage.height
                );

                const drawWidth = backgroundImage.width * scale;
                const drawHeight = backgroundImage.height * scale;
                const offsetX = (WIDTH - drawWidth) / 2;
                const offsetY = (HEIGHT - drawHeight) / 2;

                ctx.drawImage(
                    backgroundImage,
                    offsetX,
                    offsetY,
                    drawWidth,
                    drawHeight
                );
            } else {
                ctx.fillStyle = "#77b9dc";
                ctx.fillRect(0, 0, WIDTH, HEIGHT);
            }

            // Personaje y enemigos
            drawPlayer();

            for (const obstacle of state.obstacles) {
                drawObstacle(obstacle);
            }

            // Puntuación
            ctx.fillStyle = "#ffd4e9";
            ctx.font = "bold 22px monospace";
            ctx.textAlign = "right";

            ctx.fillText(
                "SCORE: " + Math.floor(state.score),
                WIDTH - 25,
                35
            );

            // Game Over
            if (state.gameOver) {
                ctx.fillStyle = "rgba(12, 5, 15, 0.82)";
                ctx.fillRect(0, 0, WIDTH, HEIGHT);

                ctx.textAlign = "center";
                ctx.fillStyle = "#ff75b9";
                ctx.font = "bold 36px monospace";
                ctx.fillText("GAME OVER!", WIDTH / 2, 135);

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

        function frame(now) {
            if (!running) return;

            if (!workerMode && overlay.classList.contains("boot-hidden")) {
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

        async function loadImage(source) {
            if (workerMode) {
                const response = await fetch(source);

                if (!response.ok) {
                    throw new Error(
                        `Image load failed: ${source} (${response.status})`
                    );
                }

                return await createImageBitmap(await response.blob());
            }

            return await new Promise((resolve, reject) => {
                const image = new Image();

                image.onload = () => resolve(image);
                image.onerror = () => reject(
                    new Error(`Image load failed: ${source}`)
                );

                image.src = source;
            });
        }

        async function start(canvasElement) {
            ctx = canvasElement.getContext("2d");
            if (!ctx) return;

            // Cargar las tres imágenes antes de iniciar el primer fotograma.
            try {
                [backgroundImage, reimuImage, enemyImage] = await Promise.all([
                    loadImage(backgroundSrc),
                    loadImage(reimuSrc),
                    loadImage(enemySrc)
                ]);
            } catch (error) {
                console.error(
                    "Touhou Runner: no se pudieron cargar las imágenes.",
                    error
                );
            }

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

    // Detectar compatibilidad con Web Worker y OffscreenCanvas
    const isAppleMobile =
        /iPad|iPhone|iPod/.test(navigator.userAgent) ||
        (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

    const canUseWorker =
        !isAppleMobile &&
        typeof Worker !== "undefined" &&
        typeof OffscreenCanvas !== "undefined" &&
        typeof canvas.transferControlToOffscreen === "function";

    let worker = null;
    let fallbackJump = null;

    if (canUseWorker) {
        try {
            const workerSource =
                `(${runnerEngine.toString()})(true, null, ${WIDTH}, ${HEIGHT}, ${GROUND}, ${JSON.stringify(backgroundUrl)}, ${JSON.stringify(reimuUrl)}, ${JSON.stringify(enemyUrl)});`;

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

    // Alternativa para Safari antiguo
    if (!worker) {
        fallbackJump = runnerEngine(
            false,
            canvas,
            WIDTH,
            HEIGHT,
            GROUND,
            backgroundUrl,
            reimuUrl,
            enemyUrl
        );
    }

    function jump() {
        if (worker) {
            worker.postMessage({ type: "jump" });
        } else if (fallbackJump) {
            fallbackJump();
        }
    }

    // Controles táctiles
    canvas.addEventListener("pointerdown", () => {
        // No cancelar el gesto: en iPadOS Safari Pygbag necesita
        // recibir el tap sintético para iniciar el runtime y el audio.
        jump();
    });

    // Controles de teclado
    window.addEventListener("keydown", event => {
        if (
            !overlay.classList.contains("boot-hidden") &&
            (event.code === "Space" || event.code === "ArrowUp")
        ) {
            event.preventDefault();
            jump();
        }
    });

    // Detener el minijuego al desaparecer la pantalla de carga
    const observer = new MutationObserver(() => {
        if (
            document.hidden ||
            overlay.classList.contains("boot-hidden")
        ) {
            if (worker) {
                worker.postMessage({ type: "stop" });
            }

            // Retirar el canvas del minijuego para dejar visible el canvas de Pygame.
            canvas.remove();
            observer.disconnect();
        }
    });

    observer.observe(overlay, {
        attributes: true,
        attributeFilter: ["class"]
    });

})();
