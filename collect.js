// run in the Chrome console while on a fomo.family profile page
// (logged in). it opens the Following list, scrolls it, and saves the
// handles to localStorage. i did this for each trader on my list.

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function getFollowing() {
  const handle = location.pathname.split("/")[2];

  // click the "Following" button on the profile
  const btn = [...document.querySelectorAll("button")]
    .find(b => /Following$/.test(b.innerText.trim()));
  btn.click();
  await sleep(3000);

  // scroll the list and grab every @handle
  const found = new Set();
  for (let i = 0; i < 40; i++) {
    const box = [...document.querySelectorAll("div")]
      .filter(d => /Following \(/.test(d.innerText))
      .sort((a, b) => a.innerText.length - b.innerText.length)[0];
    (box.innerText.match(/@[\w.]+/g) || []).forEach(h => found.add(h.slice(1)));
    const scroller = [...box.querySelectorAll("*")].find(e => e.scrollHeight > e.clientHeight);
    if (scroller) scroller.scrollTop += 600;
    await sleep(600);
  }

  // save
  const db = JSON.parse(localStorage.getItem("fomo") || "{}");
  db[handle] = [...found];
  localStorage.setItem("fomo", JSON.stringify(db));
  console.log(handle, found.size);
}

getFollowing();
