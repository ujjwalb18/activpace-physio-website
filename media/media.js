/* ==========================================================================
   MEDIA LIBRARY — photos and videos shown on the Gallery page
   (and the first few on the Home page).

   HOW TO ADD SOMETHING
   1. Photos: put the file in  media/images/   (e.g. media/images/gym.jpg)
   2. Videos: put the file in  media/videos/   (e.g. media/videos/exercise.mp4)
      Keep videos under ~50 MB (GitHub's limit is 100 MB per file).
      For longer videos, upload to Vimeo or YouTube and use the "vimeo" /
      "youtube" type below. It streams faster and costs no hosting space.
   3. Add an entry to the list below. Order here = order on the page.

   ENTRY TYPES
   { type: "image",   src: "media/images/file.jpg", caption: "...", alt: "..." }
   { type: "video",   src: "media/videos/file.mp4", poster: "media/images/thumb.jpg", caption: "..." }
   { type: "vimeo",   id: "1163108605", hash: "d0ebee3275", caption: "..." }
     (hash is only needed for unlisted videos: it's the h= part of the share link)
   { type: "youtube", id: "dQw4w9WgXcQ", caption: "..." }

   category (optional) — "clinic", "treatment", "exercise", "team", "classes"
   ========================================================================== */
window.MEDIA = [
  {
    type: "vimeo",
    id: "1163108605",
    hash: "d0ebee3275",   // private-link code for unlisted Vimeo videos (the h= part of the share link)
    caption: "Inside ActivPace Physiotherapy",
    poster: "https://i.vimeocdn.com/video/2119173450-f0686246349c2e0b58fa21da46d09c11f8756cf63c6e52fab0639091ffc2493d-d_1280x720",
    category: "clinic"
  },
  {
    type: "image",
    // Currently loaded from the GoDaddy site. Copy the original photo into
    // media/images/reception.jpg and change this to "media/images/reception.jpg"
    src: "https://img1.wsimg.com/isteam/ip/0b987574-a616-498d-b56b-0c673b8038a7/APP.jpg/:/rs=w:1200,m",
    alt: "ActivPace Physiotherapy reception area with green chairs and timber floors",
    caption: "Our reception, 182 Glynburn Road, Tranmere",
    category: "clinic"
  }
];
