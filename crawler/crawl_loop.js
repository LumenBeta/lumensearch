const Redis = require('ioredis');
const { fetchPage } = require('./crawl');
const fs = require('fs');
const path = require('path');

const redis = new Redis({ host: process.env.REDIS_HOST || 'redis', port: process.env.REDIS_PORT || 6379 });

async function politeWaitForHost(url) {
  // Basic politeness: sleep 1000ms between requests (tune per-host later)
  return new Promise(res => setTimeout(res, 1000));
}

async function run() {
  console.log("Crawler started, waiting for URLs in Redis queue 'crawl_queue'...");
  while(true) {
    try {
      const res = await redis.brpop('crawl_queue', 0);
      if (!res) continue;
      const url = res[1];
      console.log("Crawling:", url);
      // polite wait (very important)
      await politeWaitForHost(url);
      const html = await fetchPage(url);
      const filename = `output-${Date.now()}-${Math.random().toString(36).slice(2,8)}.html`;
      const outPath = path.join('/app/output', filename);
      fs.writeFileSync(outPath, html);
      // push to index queue
      await redis.lpush('index_queue', JSON.stringify({ url, filename }));
      console.log("Saved & queued for index:", filename);
    } catch (err) {
      console.error("Crawler error:", err);
      await new Promise(r => setTimeout(r, 5000));
    }
  }
}

run();
