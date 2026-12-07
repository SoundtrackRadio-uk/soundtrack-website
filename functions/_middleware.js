// Send www.soundtrackradio.co.uk to soundtrackradio.co.uk (the main address), and keep test copies of the site out of Google.
const MAIN = "soundtrackradio.co.uk";
const OTHER = "www.soundtrackradio.co.uk";
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === OTHER) {
    url.hostname = MAIN;
    return Response.redirect(url.toString(), 301);
  }
  const res = await context.next();
  // Old AIIR /artist/... addresses with no composer page of their own go to the composers list
  if (res.status === 404 && url.pathname.startsWith("/artist/")) {
    return Response.redirect(url.origin + "/composers/", 302);
  }
  if (url.hostname !== MAIN) {
    const r = new Response(res.body, res);
    r.headers.set("X-Robots-Tag", "noindex, nofollow");
    return r;
  }
  return res;
}
