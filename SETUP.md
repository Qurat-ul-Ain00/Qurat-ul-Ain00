# Setup

Everything here is ready to use. It takes about ten minutes.

## 1. Put the files in your profile repository
1. On GitHub, open the repository named exactly **Qurat-ul-Ain00** (it already exists on your account). Its README is what appears on your profile.
2. Unzip this package. Upload everything, keeping the folder structure:
   - `README.md` (replace the existing one)
   - `SETUP.md` (optional, you can leave it out)
   - the `assets` folder
   - the `scripts` folder
   - the `.github` folder (it starts with a dot, so on a Mac or Linux press Ctrl+Shift+. to show hidden folders)
3. Easiest way: install GitHub Desktop or use Git on your computer. Clone the repository, copy the files in, commit and push. Uploading through the website works too, but the `.github` folder is awkward there.
4. Open github.com/Qurat-ul-Ain00 and refresh. Your profile should now show the new design.

## 2. Turn on the automatic stats
1. In the repository go to **Settings > Actions > General**. Under *Workflow permissions* choose **Read and write permissions** and save.
2. Go to the **Actions** tab, choose **Update profile stats**, and click **Run workflow**.
3. After a minute the three "Footprints" images fill in with your real numbers. After that they refresh every day by themselves.

These images are drawn by a small script in this repository, so they do not depend on any outside website. Until the first run they show a short placeholder instead of fake numbers.

## 3. Check these before you share the profile
- **Bahria Student Handbook and Weather Data Exploration:** the cards currently link to your repositories page. Open `README.md`, find those two links, and replace them with the exact repository URLs.
- **MedGuard:** the card links to `github.com/Qurat-ul-Ain00/medguard`. That only works if you upload the MedGuard project under that name. If you use another name, change the link.
- **Descriptions:** I wrote each project description from what you told me. Make sure each one matches what the project really does, and edit the SVG text or tell me what to change.
- **Internships:** the Mind section mentions School of AI and Arclat. Remove or reword it if you prefer.
- **Pinned repositories:** on your profile click *Customize your pins* and choose up to six repositories to feature.

## 4. Changing things later
- Text on the page: edit `README.md`.
- Text inside the graphics: open the `.svg` files in any text editor and change the words between the `<text>` tags.
- Colours: the palette is in each SVG as hex codes (#17172B, #22223B, #B9A7E8, #9EB7E8, #D9A6C2, #F5F3FA).
- If you later start formal research, update "The Next Frontier" section so it stays accurate.
