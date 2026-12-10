# Smart Home Picks

Smart Home Picks shop site — https://smarthomepicks.vercel.app/

Single-page site (`index.html`). All 12 "View on Amazon" buttons link to
Amazon with the Associates tag `stickexplains-20`: the two products with
direct product links keep their `dp/...?tag=stickexplains-20` URLs, and the
other ten use Amazon search links built by `amazonUrl(p)` with
`&tag=stickexplains-20` appended.

Deploy: connect this repository to the `smarthomepicks` project on Vercel.
