# Alisha Somerville Job Search Dashboard – Activity Log

## 2026-02-17 – Initial Build

**Session:** alisha-job-search-2026-02-17-initial-build

### Summary
- Created standalone job search dashboard based on la-job-search framework
- Scraped real job listings from multiple sources (Indeed, LinkedIn, Glassdoor, BuiltIn, USAJobs, Greenhouse, company career pages)
- Pre-populated with 30 real current listings from: AECOM, Jacobs, Kimley-Horn, GE Vernova, SOLV Energy, ICF, ERM, Ramboll, Stantec, WSP, Arcadis, HDR, Tetra Tech, TRC, Terracon, Apex, SCS Engineers, RK&K, Google, City of Decatur, Colonial Pipeline, Giga Energy, Harbinger, Sierra Piedmont, S&ME, Blew & Associates, EPA/USAJOBS, Dept of Commerce/EDA
- Built fit scoring engine (0-100) based on title match, location, salary, and keyword overlap
- Built cover letter generator tailored to job description keywords
- Built match report generator with justifications
- Green/earth-toned UI theme
- Pipeline analytics with funnel, score distribution, salary analysis
- CSV import/export support

### Next Steps
- Test locally and iterate on UI
- Deploy to Vercel
- Add more listings as they come in
