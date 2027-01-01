# Portfolio

The site at [shubhambind.website](https://shubhambind.website). There is nothing to build while you work on it:
`index.html` draws the page and the 3D islands from `content.json`.

## Change what it says

Edit `content.json`. Numbers, navigation, islands and the path between them follow from it.

- **Add a project:** add an entry to `projects`. `id` must be unique and not `home`, `more`, `skills` or `contact`.
  `stat`, `repo`, `url` and `says` are optional.
  `repo` is the repository's name on GitHub, and `url` is where the project runs.
- **Pick its island:** set `scene` to `computer`, `camera`, `huts`, `easel`, `house`, `database`, `table`, `stall`, `crates`,
  `mailbox` or `cottage`. To draw a new one, add it to `scenes` in `index.html`.
- **Add a smaller project without editing anything:** give the repository the topic `portfolio` on GitHub. Its name,
  description and language appear on the "smaller things" island. To write one by hand, add it to `more.items`; leave out
  `repo` if the code isn't public, and it shows without a link.

"Updated 3 days ago", languages and the last code push come from GitHub when the page opens. If GitHub can't be reached,
the page shows without them.

## Change the 3D models

The islands and the traveller are made in Blender by the scripts in `blender/`: `cottage.py` for home, `landmarks.py` for
the rest, `traveller.py`, and shared pieces in `kit.py`. After editing one, run `bash blender/build.sh` to rebuild
`models/`, or name the ones that changed: `bash blender/build.sh huts stall`. Where the traveller stands, the night lights
and the moving pieces are set in `dressed` in `index.html`.

If a model can't load, the page draws a simpler island instead. Add `?plain` to see those.

## Run it

    python3 -m http.server

Open <http://localhost:8000>. Add `?hour=22` to preview another time of day. Opening the file directly doesn't work,
because browsers won't load `content.json` that way.

## Deploy

Merging or pushing to `main` deploys by itself: `.github/workflows/deploy.yml` copies `index.html`, `content.json`,
`preview.jpg`, `favicon.svg`, `robots.txt`, `sitemap.xml` and `models/` to the web server, then checks that the live site
matches. To add another file to the site, add it to `SITE` and `paths` there. To deploy again by hand, choose Deploy on
the Actions tab, then Run workflow.

Before copying, `prerender.mjs` writes the text from `content.json` into `index.html`, so search engines can read the page
without running its scripts. Don't commit its output: run `node prerender.mjs index.html some-other-file.html` to look at it.

To undo a deploy, revert the commit on `main`. The key lives in the repository's `production` environment. It belongs to the
server's `deploy` user and can only write to the site's folder.
