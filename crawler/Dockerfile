FROM node:20-bullseye-slim

# deps for Playwright Chromium
RUN apt-get update && apt-get install -y \
    libnss3 libatk1.0-0 libatk-bridge2.0-0 libx11-xcb1 libxcomposite1 libxrandr2 libasound2 libgbm1 libgtk-3-0 ca-certificates fonts-liberation \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY package.json package-lock.json* ./
RUN npm install --no-audit --no-fund
# install playwright browsers
RUN npx playwright install --with-deps chromium

COPY crawl.js crawl_loop.js ./
RUN mkdir -p /app/output
VOLUME ["/app/output"]
CMD ["npm", "run", "start"]
