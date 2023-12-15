# Quantitative Neurobiology

Notes, assignments, and code for Quantitative Neurobiology (Spring 2024).

[jmxpearson.com/quantitative-neurobio](http://jmxpearson.com/quantitative-neurobio)

# Layout of the repo:
[GitHub pages](https://pages.github.com) repositories can look complicated because they use [Jekyll](https://jekyllrb.com) which does a lot of stuff for you automagically. As a result, most of editing the site just comes down to knowing where things are and what to edit.

So here's the breakdown:
- `week1`, `week2`, etc.: These are folders containing the in-class and homework solutions for each week. Those are Jupyter notebooks (`.ipynb`), which you'll have to convert to `.html` for posting. More on that below.

- `docs`: This is where all the documents used to make the website are located. Anything outside this folder is invisible to Jekyll.
    - `_config.yml`: Configuration information for the site. URLs for videos, data, etc. This is in [YAML](https://yaml.org), which is what Jekyll uses.
    - `_exercises`: Every markdown (`.md`) file in this folder is automatically added to the `exercises` page for the site. (The Jekyll code that does this is in `exercises.md`.) The important info is in yaml at the top: it tells Jekyll what week and session to file each markdown file under.
    - `_includes`: HTML for the header, footer, and sidebar.
    - `_layouts`: Page configuration information.
    - `_posts`: This is where blog posts go, each one in its own markdown file. Posts from previous years are in `previous/posts/<year>`. 
    - `_site`: This is the folder where _Jekyll_ puts the finished site html files. **_We do not edit this folder._**
    - `_solutions`: This is where the _html_ versions of the solution notebooks reside. _These files are accessible to the web._ 
    - `css`: Page styling info.
    - `index.html`, `exercises.md`, `solutions.md`: These are the main page and template files for the exercises and solutions pages. Jekyll uses the latter two to automatically create the final html pages from the contents of the correspondingly-named folders.
    - `previous`: Again, contains two types of archived material:
      - `posts`: Old blog posts from previous years.
      - `solutions`: Old html versions of solutions.

# Information for TAs
## How to make a blog post:
1. If you want to post a revised version of an old post, find it in `previous/posts/<year>`, save it under a new name in `_posts` (with the correct date), and change any needed information in the yaml header. To emphasize: the post _must_ be named by date so that it shows up in the correct order.
2. Add the file, commit, and push. GitHub Pages will handle the rest.

## How to post solutions
1. Start from the appropriate solutions Jupyter notebook. This will be in one of the `weekX` top-level folders.
1. With the notebook running, go to **File > Export Notebook As... > Export Notebook to HTML**. For in-class assignments, file names are formatted `week-<week>-<session>.html`. For homeworks, it's `week-<week>-hw.html`.
1. Save this html file to the `docs/_solutions` folder.
1. **Important**: In order for Jekyll to handle the file appropriately, _it must have a header_. So you need to open the HTML file in an editor and add two lines at the top like this:
   ```
   ---
   ---
   ```
    Once you save that, everything should work just fine.
1. Finally, go into the corresponding markdown file in the `_exercises` folder and uncomment the link to the solution at the very bottom. Now go to `solutions.md` and uncomment the relevant link there. As long as you've named everything correctly, this link should work.