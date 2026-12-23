# Recent matches on the god page: design (2026-12-23)

**Why.** Let a player see what real games on a god look like now, beside
Ichor's build, and reach older patches, because most patches barely change how
a god is built (Jacob, 2026-12-23).

**Done when** every god with stored games shows them on its page, each filter
works alone and combined, older patches open separately from the current one,
it holds up on phone and desktop, and the daily refresh keeps it current.

**What it shows.** A "Recent matches" disclosure, first under the build. Newest
first: result, role, rank, date, aspect, items, starter, relic, enemies. The
list scrolls inside a fixed height and adds games as it scrolls. Filters: role,
rank band, aspect, result, patch. They live in the link. Older patches sit
under their own heading, closed until opened or picked in the patch filter.

**Non-goals.** No win rate (no-aspect games before the census are a sample), no
KDA or player names (not stored), no Joust or Arena games (none exist), no
change to any score or build.

**Approaches.**
1. *A small file per god per patch, read when the section opens* (chosen).
   Closed patches' files stop changing, and an older patch costs nothing until
   someone opens it.
2. Put the games in `index.json`. Every visitor would download every god's.
3. Ask SmiteBrain live. It serves only the newest two patches, and a page view
   would depend on it.

**Retention (Jacob, 2026-12-23: "Let's do current plus three").** The match
store keeps four patch windows, was three. OB47 and earlier are already gone.

**Rank.** The source's number. Obsidian is the floor of what is collected;
Master+ is 4400 and up (`aspect_matches.DIVISION`). No other band's floor is
known here, so none is offered.
