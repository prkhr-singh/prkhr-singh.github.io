# The Feed: comic source

The panels on `/ai/the-feed/` are drawn in code. `lib.js` holds the shared drawing parts (people, bubbles, tweet cards, doors, panels), and `ch1.js` to `ch7.js` hold one chapter each as rows of panels.

To rebuild the page fragment after an edit:

```
node _tools/the-feed/site.js _includes/the-feed-book.html
```

`build.js` builds a standalone preview page (`out/index.html`) with the same panels.
