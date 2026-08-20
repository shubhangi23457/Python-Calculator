# Simple Calculator (Static Website)

A browser-based calculator, ported from the original Python/Tkinter desktop app
so it can be hosted on **GitHub Pages** with no server required.

## Structure

```
calculator-site/
├── index.html
├── css/
│   └── style.css
├── js/
│   └── script.js
└── README.md
```

## Deploying to GitHub Pages

1. Create a new repository on GitHub (or open an existing one).
2. Upload these files, keeping the folder structure above (`index.html` at the
   repository root, `css/` and `js/` as subfolders).
3. Commit the changes.
4. Go to your repository's **Settings** tab.
5. Open **Pages** in the left sidebar.
6. Under "Build and deployment", choose **Deploy from a branch**.
7. Select the **main** branch.
8. Select the **/ (root)** folder.
9. Click **Save**.
10. Wait a minute or two for GitHub to build and deploy the site.
11. Open the generated URL, shown at the top of the Pages settings page.

## Final URL format

```
https://USERNAME.github.io/REPOSITORY-NAME/
```

Replace `USERNAME` with your GitHub username and `REPOSITORY-NAME` with the
name of the repository you uploaded these files to.
