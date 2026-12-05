# The to-do app on Fly (todo.sdd): the pages on Bun (screen/serve.ts) on XTDB at grace-todo-xtdb.internal (fly.toml).
# Bun 1.4.5, slim, pinned by digest.
FROM oven/bun:1.4.5-slim@sha256:b780593f3e10918cbdaec3d5a08d52224b9198069a65eb47812085c2ec007643
WORKDIR /app
COPY package.json package-lock.json ./
RUN bun install
COPY . .
RUN bun run screen:css
ENV NODE_ENV=production GRACE_STORE=xtdb PORT=8080
EXPOSE 8080
CMD ["bun", "screen/serve.ts"]
