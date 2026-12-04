// Keep test copies of the site out of Google.
// Only www.soundtrackradio.co.uk / soundtrackradio.co.uk may be indexed.
export default async (request, context) => {
  const res = await context.next();
  const host = new URL(request.url).hostname;
  if (host !== "www.soundtrackradio.co.uk" && host !== "soundtrackradio.co.uk") {
    res.headers.set("X-Robots-Tag", "noindex, nofollow");
  }
  return res;
};
export const config = { path: "/*" };
