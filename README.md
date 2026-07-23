# Suncoast Flooring & Epoxy Website

Professional SEO-optimized website for [suncoastflooringepoxy.com](https://suncoastflooringepoxy.com).

## Company Info

- **Business:** Suncoast Flooring & Epoxy
- **Address:** 5005 W Laurel St, Suite 100, Tampa, FL 33607
- **Phone:** 813-666-0115
- **Email:** info@suncoastflooring.com
- **Hours:** Mon–Sat 9 AM – 7 PM, Closed Sundays

## Google Business Categories

- Primary: Flooring Contractor
- Secondary: Tile Contractor, Wood Flooring Contractor, Carpet Installer

## SEO Features

- LocalBusiness + FAQ schema markup on homepage
- Service schema on all service pages
- Unique meta titles & descriptions per page
- `sitemap.xml` and `robots.txt`
- IndexNow key: `a7f3c9e2b8d14f6a9c2e5b7d4f8a1c3e`
- Canonical URLs, Open Graph, Twitter Cards
- Geo meta tags for Tampa
- Single branch (one Tampa location)

## Pages

| Page | URL |
|------|-----|
| Home | `/` |
| About | `/about.html` |
| Contact | `/contact.html` |
| Portfolio | `/portfolio.html` |
| Services | `/services/` |
| Service Areas | `/service-areas/` |

## Deployment

Static site — deploy to any web host (Netlify, Vercel, Hostinger, etc.):

```bash
# Serve locally for preview
npx serve .
```

Point `suncoastflooringepoxy.com` DNS to your host and upload all files.

### IndexNow Setup

After deployment, submit URLs to Bing/Yandex:

```bash
curl "https://api.indexnow.org/indexnow?url=https://suncoastflooringepoxy.com/&key=a7f3c9e2b8d14f6a9c2e5b7d4f8a1c3e"
```

The key file must be accessible at:
`https://suncoastflooringepoxy.com/a7f3c9e2b8d14f6a9c2e5b7d4f8a1c3e.txt`

## Structure

```
├── index.html
├── about.html
├── contact.html
├── portfolio.html
├── css/styles.css
├── js/main.js
├── images/
├── services/
├── service-areas/
├── robots.txt
├── sitemap.xml
└── a7f3c9e2b8d14f6a9c2e5b7d4f8a1c3e.txt
```
