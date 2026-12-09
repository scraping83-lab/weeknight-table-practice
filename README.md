# weeknight-table

Weeknight Table publishes weeknight recipes as a web page. The recipes live in `recipes.json` and are rendered into `templates/recipes.html` (the brand page with the search box and the under-30-minutes filter) and published as a static site from this repository.

Last month a recipe went live whose stated calories per serving did not match what its ingredients added up to, and another listed a 200-minute cook time in the weeknight section. From now on no recipe change merges unless every recipe has its name, time, servings, calories per serving and at least three ingredients, the time is between 5 and 180 minutes, and the calories per serving match the ingredient totals within 10%. The page is rebuilt from the data on every change.
