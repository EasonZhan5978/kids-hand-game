// 小手動動腦線上版的 Cloudflare Worker（2026-12-05 電腦端天海寫）
// 為什麼這樣寫：原本線上版的回應標頭有 cache-control: no-cache 和 permissions-policy: camera=(self)
//   （鏡頭權限一定要留，不然手勢辨識打不開鏡頭）；首頁和 /index.html 回網頁，其他路徑回 404，照原本行為。
// 網頁本體由 deploy.sh 從 ../src/index.html 複製進來，wrangler 用 Text 規則把它當字串打包。
import html from "./index.html";

const HEADERS = {
  "content-type": "text/html; charset=utf-8",
  "cache-control": "no-cache",
  "permissions-policy": "camera=(self)",
};

export default {
  async fetch(request) {
    const { pathname } = new URL(request.url);
    if (pathname === "/" || pathname === "/index.html") {
      return new Response(html, { headers: HEADERS });
    }
    return new Response("Not found", { status: 404 });
  },
};
