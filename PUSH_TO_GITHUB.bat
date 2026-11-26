@echo off
REM Script to push the news_crew project to GitHub
REM Prerequisites: Create tech-newsletter repository on https://github.com/new first

echo Creating GitHub repository connection...
git remote add origin https://github.com/pksmagi/tech-newsletter.git
git branch -M main
git push -u origin main

echo.
echo Done! Your code is now on GitHub at:
echo https://github.com/pksmagi/tech-newsletter
pause
