# rdrsss.com

Personal site built with Hugo 0.172.2. Hugo alone can serve the site with `hugo server -D`.

## Development

Use Node 26 with npm, Make, Python 3 and Hugo. The optional external link check uses curl.

| Command | Purpose |
| --- | --- |
| `make setup` | Install locked development dependencies. |
| `make serve` | Preview with drafts at <http://localhost:1313/>. |
| `make check` | Lint, build for production and verify local links, anchors, sitemap and feeds. |
| `make links` | Also request external links. Network failures and rate limits may affect results. |
| `make lint` | Run Stylelint, markdownlint, html-validate and Prettier. |
| `make format` | Format CSS, data and lint configuration. |
| `make build` | Generate the minified site in `public/`. |
| `make clean` | Remove generated `public/` and `.check/` directories. |

## Content

Edit content/_index.md and content/about.md. Add work under content/projects using the existing files as examples. The repo field is the repository name under locusipse. Contact links live in hugo.toml.

Create posts with `hugo new content writing/my-post.md`. Add a one-sentence summary. Review the text and date before changing draft to false. Edit data/notes.json for external Locus Ipse links. Both RSS endpoints include personal posts and these selected links. Review the project summaries before publishing.

## Publishing

GitHub Actions runs checks only. Before merging the migration, configure GitHub Pages to deploy Hugo’s generated `public/` from master via Actions. The root HTML file used for branch publishing is gone on this branch. Keep the custom domain rdrsss.com.

The homepage ornament is an inline SVG in layouts/_partials/ripples.html. It inherits the theme colors.
