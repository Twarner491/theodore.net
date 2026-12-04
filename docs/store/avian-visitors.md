---
hide:
  - navigation
  - toc
  - feedback
template: index.html
search:
  exclude: true
title: Avian Visitors
product: true
order: 1
id: avian-visitors
metaCatalogId: avian-visitors
published: true
teaser: A battery-powered e-paper frame that collages birds heard near your ZIP code.
sub: A battery-powered e-paper frame that collages birds heard near your ZIP code.
description: A battery-powered e-paper frame that collages birds heard near your ZIP code.
imageBase: /assets/images/AvianVisitors/
images:
  - avianAssembledTop.png
  - avianAssembledBack.png
  - avianAssembledSide.png
defaultBuild: assembled-continuous
project: /projects/AvianVisitors/
related:
  - avian-mic
storeListings:
  - category: products
    build: assembled-continuous
    variants:
      - assembled-continuous
    title: Avian Visitors
variants:
  - id: assembled-continuous
    image: avianAssembledTop.png
    label: Assembled
    status: available
    productionBatchGroup: avian-visitors
    price: 699
    weight: 4
    stripePrice: price_1UAyqjRPSNpqisAPDHJxogp3
    stripePriceLive: price_1URc2XRPSNpqisAPNxAEEUEQ
    maxQuantity: 20
    shippingProfile: contiguous-us-ground
    softwareNote: I assemble each frame by hand. Batches 1 and 2 are expected to ship by the end of 2026, and I'm working hard to get subsequent batches out as soon as possible.
    contents:
      - Fully assembled 13.3-inch e-paper frame with rechargeable battery
      - Wall-hanging hardware
# Retain the original catalog fields for signed Batch 1/2 callbacks and fulfillment retries.
# Retired builds cannot create or update checkout sessions.
retiredVariants:
  - id: assembled-batch-2
    image: avianAssembledTop.png
    label: Assembled (Batch 2)
    status: available
    batchLabel: Batch 2
    price: 699
    weight: 4
    stripePrice: price_1UAyqjRPSNpqisAPDHJxogp3
    stripePriceLive: price_1URc2XRPSNpqisAPNxAEEUEQ
    maxQuantity: 20
    shippingProfile: contiguous-us-ground
    inventorySku: avian-gen3-batch-02
    batchSize: 30
    contents:
      - Fully assembled 13.3-inch e-paper frame with rechargeable battery
      - Wall-hanging hardware
  - id: assembled
    image: avianAssembledTop.png
    label: Assembled
    # Drop gate: the page (and the email countdown image) counts down to launchAt (quoted UTC;
    # Thu Oct 29, 9:00 AM PT). soldout never sells; to open by itself at launchAt, set
    # status: available ahead of time (with stripePriceLive and inventory provisioned).
    # Checkout refuses this variant before launchAt. Leave launchAt in place after the drop.
    status: available
    launchAt: "2026-10-29T16:00:00Z"
    launchLabel: Batch 1
    price: 699
    weight: 4   # PLACEHOLDER (Teddy, 2026-10-17): guessed from the kit, maybe slightly over. Weigh a packed
                #   frame and update it before Oct 29 9 AM PT or after Batch 1 settles: orders in flight are bound to it.
    stripePrice: price_1UAyqjRPSNpqisAPDHJxogp3
    stripePriceLive: "price_1URc2XRPSNpqisAPNxAEEUEQ"
    localPreview: true
    maxQuantity: 20
    shippingProfile: contiguous-us-ground
    inventorySku: avian-gen3-batch-01
    batchSize: 20
    batchSizePrivate: true   # never show "N of 20"; only "Only N left" at 5 or fewer
    softwareNote: This is a one-man shop. I assemble each frame by hand. Batch 1 will ship by the end of 2026.
    contents:
      - Fully assembled 13.3-inch e-paper frame with rechargeable battery
      - Wall-hanging hardware
sections:
  - label: How it works
    embed: >-
      <div class="embed-frame"><div class="embed-inner">
        <button class="pe-video-play" type="button" aria-label="Play the Avian Visitors unboxing video">
          <img src="/assets/images/AvianVisitors/unboxing.webp" alt="" width="960" height="540" loading="lazy" decoding="async">
          <svg aria-hidden="true" width="64" height="44" viewBox="0 0 64 44">
            <rect width="64" height="44" rx="12" fill="#f03"/>
            <path d="M26 12v20l17-10z" fill="#fff"/>
          </svg>
        </button>
        <template><iframe src="https://www.youtube.com/embed/qObmSdn5nhQ?autoplay=1&amp;playsinline=1"
          title="Theodore.net&#39;s new dynamic bird-collaging wall art"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
          referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></template>
      </div></div>
    html: >-
      The framed e-ink display dynamically updates to show a collage of the birds heard most recently near your ZIP code.
      Pairs with <a href="/store/avian-mic/">Bird Mic Kit</a> or <a href="https://www.birdweather.com/shop-birdweather-puc" target="_blank" rel="noopener noreferrer">BirdWeather PUC</a> to populate the screen with your own bioacoustics data. Not required.
  - boxContents: true
  - label: Dimensions
    html: 11.75 × 14.75 × 0.96 in
---

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <script src="https://kit.fontawesome.com/79ff35ecec.js" crossorigin="anonymous" defer></script>
  <link rel="stylesheet" href="/assets/css/index.css">
  <link rel="stylesheet" href="/assets/css/store.css">
  <link rel="stylesheet" href="/assets/css/header.css">
</head>

<body>

  <nav class="main-navigation">
    <ul>
      <li><a class="home" href="https://teddywarner.com"><span class="navnum">01</span> Home</a></li>
      <li><a class="proj" href="/projects"><span class="navnum">02</span> Projects</a></li>
      <li><a class="writ" href="/writings"><span class="navnum">03</span> Writing</a></li>
      <li><a class="stor" href="/store"><span class="navnum">04</span> Store</a></li>
    </ul>
  </nav>

  <div class="blur-overlay"></div>

  <main data-scroll-container>
  <div class="content-container">
    <section class="intro-section">
      <div class="content1">
        <div id="product-detail" data-product="avian-visitors"><!-- rendered by store.js --></div>
      </div>
    </section>

    <section class="footer">
      <div class="content8">
        <div class="socialpar"><a target="_blank" href="https://github.com/Twarner491" aria-label="GitHub Profile"><i class="fa-brands fa-github"></i></a></div>
        <div class="socialpar"><a target="_blank" href="https://x.com/intent/follow?screen_name=WarnerTeddy" aria-label="X (Twitter) Profile"><i class="fa-brands fa-x-twitter"></i></a></div>
        <div class="socialpar"><a target="_blank" href="mailto:teddy@warner.net" aria-label="Send Email"><i class="fa-solid fa-paper-plane"></i></a></div>
        <a href="/licensing/"><p class="copyright">Copyright © 2026 Teddy Warner</p></a>
        <p class="store-legal"><a href="/privacy">Privacy</a> <a href="/terms">Terms</a> <a href="/returns">Returns</a></p>
      </div>
    </section>
  </div>
  <h1 style="display:none;">Avian Visitors - Teddy Warner</h1>
  </main>

  <script src="/assets/js/store.js" defer></script>
  <script src="/assets/js/header.js" defer></script>
</body>
</html>
