#!/usr/bin/env python3
"""Generate all CLSEPA HTML pages."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1.0"/>
  <title>{title}</title>
  <meta name="description" content="{desc}"/>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet"/>
  <script src="https://unpkg.com/lucide@0.344.0/dist/umd/lucide.min.js" defer></script>
  <link rel="stylesheet" href="base.css"/>
  <link rel="stylesheet" href="style.css"/>
  {extra_head}
</head>
<body>
  <a href="#main" class="sr-only" style="position:absolute;top:-100%;left:var(--space-4);z-index:100;background:var(--color-primary);color:#fff;padding:.5rem 1rem;border-radius:var(--radius-md)" onfocus="this.style.top='8px'" onblur="this.style.top='-100%'">Skip to main content</a>
  <!-- Header & footer injected by shared.js -->
  <main id="main">
"""

FOOT = """
  </main>
  <script src="shared.js"></script>
</body>
</html>"""

# ==================== INDEX.HTML ====================
pages = {}

pages['index.html'] = {
  'title': 'Community Legal Services in East Palo Alto | Free Legal Aid',
  'desc': 'CLSEPA provides free, transformative legal services in immigration, housing, and economic advancement to diverse communities in East Palo Alto and beyond.',
  'extra_head': """<script type="application/ld+json">
  {"@context":"https://schema.org","@type":"LegalService","name":"Community Legal Services in East Palo Alto","alternateName":"CLSEPA","url":"https://clsepa.org","telephone":"+16503266440","email":"info@clsepa.org","address":{"@type":"PostalAddress","streetAddress":"1861 Bay Road","addressLocality":"East Palo Alto","addressRegion":"CA","postalCode":"94303","addressCountry":"US"},"description":"CLSEPA provides free, transformative legal services in immigration, housing, and economic advancement.","foundingDate":"2002","nonprofitStatus":"501(c)(3)","areaServed":{"@type":"Place","name":"East Palo Alto and surrounding communities"},"serviceType":["Immigration Law","Housing Law","Consumer Law","Civil Litigation"],"knowsLanguage":["en","es","fr","pt"]}
  </script>""",
  'body': """
    <!-- HERO -->
    <section class="page-hero tall" aria-labelledby="hero-h">
      <div class="page-hero-bg"><img src="assets/hero.png" alt="Diverse community members gathered in East Palo Alto" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="shield-check" style="width:16px;height:16px"></i> Free Legal Services for All</div>
        <h1 id="hero-h">Justice Starts Here</h1>
        <p class="hero-sub">Providing transformative legal services that empower diverse communities in East Palo Alto and beyond to build a secure and thriving future.</p>
        <div class="hero-ctas">
          <a href="get-help.html" class="btn btn-secondary btn-lg"><i data-lucide="arrow-right" style="width:20px;height:20px"></i> Get Legal Help</a>
          <a href="programs.html" class="btn btn-white btn-lg">Our Programs</a>
        </div>
        <div class="hero-stats">
          <div class="hero-stat reveal"><div class="hero-stat-num"><span class="counter" data-target="1300">0</span>+</div><div class="hero-stat-label">Clients Served Annually</div></div>
          <div class="hero-stat reveal"><div class="hero-stat-num">Since <span class="counter" data-target="2002" data-start="2002">2002</span></div><div class="hero-stat-label">Serving Our Community</div></div>
          <div class="hero-stat reveal"><div class="hero-stat-num">100%</div><div class="hero-stat-label">Free Legal Services</div></div>
        </div>
      </div>
    </section>

    <!-- PROGRAMS OVERVIEW -->
    <section class="section section-alt" aria-labelledby="prog-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="scale" style="width:16px;height:16px"></i> Our Practice Areas</span>
          <h2 id="prog-h" class="section-title">Legal Services That Transform Lives</h2>
          <p class="section-desc">Our three core programs address the most urgent legal needs of our community, providing free representation and advocacy to those who need it most.</p>
        </div>
        <div class="grid-3">
          <article class="card reveal">
            <div class="card-icon indigo"><i data-lucide="globe" style="width:24px;height:24px"></i></div>
            <h3>Immigration Program</h3>
            <p>We help immigrant survivors of domestic violence and other crimes, refugees and asylum seekers, immigrant youth and families, and those facing deportation in court.</p>
            <a href="programs-immigration.html" class="card-link">Learn More <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
          <article class="card reveal">
            <div class="card-icon green"><i data-lucide="home" style="width:24px;height:24px"></i></div>
            <h3>Housing Program</h3>
            <p>For over 15 years, our housing program has helped tenants stay in their homes. We defend against evictions, fight for habitability, and ensure safe and stable housing.</p>
            <a href="programs-housing.html" class="card-link">Learn More <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
          <article class="card reveal">
            <div class="card-icon amber"><i data-lucide="trending-up" style="width:24px;height:24px"></i></div>
            <h3>Economic Advancement</h3>
            <p>We empower clients to attain economic security by protecting their income from wage theft, scams, and fraud. Our team handles consumer law, identity theft, and debt collection.</p>
            <a href="programs-economic.html" class="card-link">Learn More <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
        </div>
      </div>
    </section>

    <!-- IMPACT STATS -->
    <section class="section" aria-labelledby="impact-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="bar-chart-3" style="width:16px;height:16px"></i> Our Impact</span>
          <h2 id="impact-h" class="section-title">Over Two Decades of Service</h2>
        </div>
        <div class="grid-4">
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="10000">0</span>+</div><div class="impact-label">Community Members Served Since 2002</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="1300">0</span>+</div><div class="impact-label">Clients Assisted Annually</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="4">0</span></div><div class="impact-label">Languages Spoken</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="22">0</span>+</div><div class="impact-label">Years of Legal Advocacy</div></div>
        </div>
      </div>
    </section>

    <!-- TESTIMONIALS -->
    <section class="section section-alt" aria-labelledby="test-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="message-circle" style="width:16px;height:16px"></i> Client Stories</span>
          <h2 id="test-h" class="section-title">Voices from Our Community</h2>
        </div>
        <div class="grid-2">
          <div class="testimonial reveal">
            <p class="testimonial-quote">"When I was facing eviction, CLSEPA stepped in and fought for my family. They helped us understand our rights and kept us in our home. I do not know what we would have done without them."</p>
            <div class="testimonial-author"><div class="testimonial-avatar">MR</div><div><div class="testimonial-name">Maria R.</div><div class="testimonial-role">Housing Program Client</div></div></div>
          </div>
          <div class="testimonial reveal">
            <p class="testimonial-quote">"CLSEPA helped me obtain my U visa after years of living in fear. Their immigration attorneys were compassionate and patient throughout the entire process. I finally feel safe."</p>
            <div class="testimonial-author"><div class="testimonial-avatar">CL</div><div><div class="testimonial-name">Carmen L.</div><div class="testimonial-role">Immigration Program Client</div></div></div>
          </div>
        </div>
      </div>
    </section>

    <!-- DONATE CTA -->
    <section class="cta-banner" aria-labelledby="donate-h">
      <div class="cta-banner-bg"><img src="assets/donate.png" alt="Family looking toward a hopeful sunrise" width="1456" height="816" loading="lazy" decoding="async"/><div class="cta-banner-overlay"></div></div>
      <div class="cta-banner-content container">
        <span class="section-label"><i data-lucide="heart-handshake" style="width:16px;height:16px"></i> Support Our Work</span>
        <h2 id="donate-h">Together We Build Justice</h2>
        <p>Your generous donation helps us provide free legal services to families and individuals who cannot afford an attorney.</p>
        <a href="donate.html" class="btn btn-secondary btn-lg"><i data-lucide="heart" style="width:20px;height:20px"></i> Donate Now</a>
      </div>
    </section>
"""
}

# ==================== ABOUT.HTML ====================
pages['about.html'] = {
  'title': 'About CLSEPA | Our Mission, History & Team',
  'desc': 'Learn about CLSEPA: our mission, history, leadership, and commitment to providing free legal services since 2002.',
  'extra_head': '',
  'body': """
    <section class="page-hero" aria-labelledby="about-hero-h">
      <div class="page-hero-bg"><img src="assets/about.png" alt="Attorney helping a family with legal paperwork" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="heart" style="width:16px;height:16px"></i> About Us</div>
        <h1 id="about-hero-h">Our Story</h1>
        <p class="hero-sub">Since 2002, Community Legal Services in East Palo Alto has provided free legal representation to over 10,000 community members.</p>
      </div>
    </section>

    <!-- MISSION -->
    <section class="section" aria-labelledby="mission-h">
      <div class="container">
        <div class="split">
          <div class="split-text reveal">
            <span class="section-label"><i data-lucide="target" style="width:16px;height:16px"></i> Our Mission</span>
            <h2 id="mission-h" class="section-title">Empowering Communities Through the Law</h2>
            <blockquote>"To provide transformative legal services that enable diverse communities in East Palo Alto and beyond to achieve a secure and thriving future."</blockquote>
            <p>CLSEPA is a community based organization funded by grants and donations from foundations, law firms, legal organizations, and individuals. Volunteer attorneys, paralegals, law students, and community volunteers work alongside dedicated staff to deliver legal services to those who would not otherwise have access.</p>
            <p>We serve San Mateo and Santa Clara counties with offices in East Palo Alto, Mountain View, and Redwood City.</p>
            <div class="lang-tags">
              <span class="lang-tag">English</span>
              <span class="lang-tag">Spanish</span>
              <span class="lang-tag">French</span>
              <span class="lang-tag">Portuguese</span>
            </div>
          </div>
          <div class="split-img reveal"><img src="assets/programs.png" alt="CLSEPA office with staff working" width="728" height="546" loading="lazy" decoding="async"/></div>
        </div>
      </div>
    </section>

    <!-- HISTORY TIMELINE -->
    <section class="section section-alt" aria-labelledby="hist-h">
      <div class="container" style="max-width:var(--content-default)">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="clock" style="width:16px;height:16px"></i> Our Journey</span>
          <h2 id="hist-h" class="section-title">History of CLSEPA</h2>
        </div>
        <div class="timeline reveal">
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">September 2002</div><h3>CLSEPA Founded</h3><p>Community Legal Services in East Palo Alto opens its doors at 1861 Bay Road, offering free legal aid to underserved residents. The organization is established as a 501(c)(3) nonprofit with a focus on immigration and housing law.</p></div>
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2005</div><h3>Housing Program Launched</h3><p>In response to the housing crisis affecting East Palo Alto tenants, CLSEPA establishes a dedicated housing program to defend against evictions and advocate for safe and stable housing conditions.</p></div>
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2010</div><h3>Economic Advancement Program Created</h3><p>CLSEPA expands its services to include economic justice, helping clients deal with consumer fraud, debt collection, identity theft, and workers' rights violations.</p></div>
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2015</div><h3>Expanded Offices</h3><p>Growing demand leads CLSEPA to open additional offices in Mountain View and Redwood City, bringing legal services closer to communities throughout Silicon Valley.</p></div>
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2020</div><h3>Adapting Through the Pandemic</h3><p>CLSEPA rapidly transitions to remote services, ensuring continued access to legal representation during the public health emergency while serving record numbers of clients.</p></div>
          <div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">Today</div><h3>1,300+ Clients Annually</h3><p>CLSEPA now serves over 1,300 clients each year across three core programs, with a team of attorneys, paralegals, and dedicated volunteers working to transform lives through the law.</p></div>
        </div>
      </div>
    </section>

    <!-- IMPACT STATS -->
    <section class="section" aria-labelledby="about-impact-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="bar-chart-3" style="width:16px;height:16px"></i> By the Numbers</span>
          <h2 id="about-impact-h" class="section-title">Our Impact</h2>
        </div>
        <div class="grid-4">
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="10000">0</span>+</div><div class="impact-label">Community Members Served</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="1300">0</span>+</div><div class="impact-label">Clients Annually</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="4">0</span></div><div class="impact-label">Languages Spoken</div></div>
          <div class="impact-card reveal"><div class="impact-num"><span class="counter" data-target="3">0</span></div><div class="impact-label">Office Locations</div></div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta-banner" aria-labelledby="about-cta-h">
      <div class="cta-banner-bg"><img src="assets/donate.png" alt="" width="1456" height="816" loading="lazy" decoding="async"/><div class="cta-banner-overlay"></div></div>
      <div class="cta-banner-content container">
        <h2 id="about-cta-h">Join Us in Building Justice</h2>
        <p>Whether you volunteer your time, make a donation, or spread the word, you can make a difference in our community.</p>
        <div class="hero-ctas" style="justify-content:center"><a href="donate.html" class="btn btn-secondary btn-lg"><i data-lucide="heart" style="width:20px;height:20px"></i> Donate</a><a href="contact.html" class="btn btn-white btn-lg">Contact Us</a></div>
      </div>
    </section>
"""
}

# ==================== PROGRAMS.HTML ====================
pages['programs.html'] = {
  'title': 'Our Programs | CLSEPA Legal Services',
  'desc': 'Explore CLSEPA programs: Immigration, Housing, and Economic Advancement. Free legal representation for East Palo Alto communities.',
  'extra_head': '',
  'body': """
    <section class="page-hero" aria-labelledby="prog-hero-h">
      <div class="page-hero-bg"><img src="assets/programs.png" alt="Legal aid office with attorneys helping clients" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="scale" style="width:16px;height:16px"></i> Our Practice Areas</div>
        <h1 id="prog-hero-h">Programs &amp; Services</h1>
        <p class="hero-sub">Three core programs providing free legal representation in immigration, housing, and economic advancement to those who need it most.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="allprog-h">
      <div class="container">
        <div class="section-header centered reveal">
          <h2 id="allprog-h" class="section-title">Explore Our Programs</h2>
          <p class="section-desc">Each program addresses a critical area of legal need in our community. Click through to learn about the specific services we offer.</p>
        </div>
        <div class="grid-3">
          <article class="card reveal" style="display:flex;flex-direction:column">
            <div class="card-icon indigo"><i data-lucide="globe" style="width:24px;height:24px"></i></div>
            <h3>Immigration Program</h3>
            <p style="flex-grow:1">We assist immigrant victims of violent crime with U visas, VAWA self petitions, DACA renewals, work authorization, asylum claims, and removal defense. Our team also provides extensive community outreach and education.</p>
            <div class="tags">
              <span class="tag">U Visas</span><span class="tag">VAWA Petitions</span><span class="tag">DACA</span><span class="tag">Asylum</span><span class="tag">Removal Defense</span><span class="tag">Work Authorization</span>
            </div>
            <a href="programs-immigration.html" class="card-link">Full Program Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
          <article class="card reveal" style="display:flex;flex-direction:column">
            <div class="card-icon green"><i data-lucide="home" style="width:24px;height:24px"></i></div>
            <h3>Housing Program</h3>
            <p style="flex-grow:1">For over 15 years, our housing program has helped tenants stay in their homes. We defend against evictions, fight for habitability, and ensure safe and stable housing for families across our community.</p>
            <div class="tags">
              <span class="tag">Eviction Defense</span><span class="tag">Tenant Rights</span><span class="tag">Habitability</span><span class="tag">Section 8</span><span class="tag">Discrimination</span><span class="tag">Rent Board</span>
            </div>
            <a href="programs-housing.html" class="card-link">Full Program Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
          <article class="card reveal" style="display:flex;flex-direction:column">
            <div class="card-icon amber"><i data-lucide="trending-up" style="width:24px;height:24px"></i></div>
            <h3>Economic Advancement</h3>
            <p style="flex-grow:1">We empower clients to attain economic security by protecting their income from wage theft, scams, and fraud. Our team handles consumer law, identity theft, debt collection, and civil litigation defense.</p>
            <div class="tags">
              <span class="tag">Consumer Fraud</span><span class="tag">Debt Collection</span><span class="tag">Identity Theft</span><span class="tag">Workers' Rights</span><span class="tag">Civil Litigation</span>
            </div>
            <a href="programs-economic.html" class="card-link">Full Program Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
          </article>
        </div>
      </div>
    </section>

    <!-- WHO WE SERVE -->
    <section class="section section-alt" aria-labelledby="who-h">
      <div class="container" style="max-width:var(--content-default)">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="users" style="width:16px;height:16px"></i> Eligibility</span>
          <h2 id="who-h" class="section-title">Who We Serve</h2>
          <p class="section-desc">Our services are available to low income residents of East Palo Alto and surrounding communities in San Mateo and Santa Clara counties. We provide services in English, Spanish, French, and Portuguese.</p>
        </div>
        <div style="text-align:center" class="reveal">
          <a href="get-help.html" class="btn btn-primary btn-lg"><i data-lucide="arrow-right" style="width:20px;height:20px"></i> Apply for Legal Help</a>
        </div>
      </div>
    </section>
"""
}

# ==================== PROGRAM DETAIL TEMPLATE ====================
def program_detail(slug, title, icon, icon_class, desc, services_html, sidebar_html, detail_html, hero_img='programs.png'):
    return {
        'title': f'{title} | CLSEPA Programs',
        'desc': desc,
        'extra_head': '',
        'body': f"""
    <section class="page-hero" aria-labelledby="pd-hero-h">
      <div class="page-hero-bg"><img src="assets/{hero_img}" alt="{title}" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span class="sep">/</span><a href="programs.html">Programs</a><span class="sep">/</span><span>{title}</span></nav>
        <h1 id="pd-hero-h">{title}</h1>
        <p class="hero-sub">{desc}</p>
        <a href="get-help.html" class="btn btn-secondary btn-lg"><i data-lucide="arrow-right" style="width:20px;height:20px"></i> Apply for This Program</a>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="grid-2" style="gap:var(--space-12)">
          <div class="detail-section reveal">
            {detail_html}
          </div>
          <div>
            <div class="sidebar reveal">
              {sidebar_html}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Services -->
    <section class="section section-alt" aria-labelledby="svc-h-{slug}">
      <div class="container">
        <div class="section-header centered reveal">
          <h2 id="svc-h-{slug}" class="section-title">Services We Provide</h2>
        </div>
        <div class="grid-3">
          {services_html}
        </div>
      </div>
    </section>

    <section class="cta-banner">
      <div class="cta-banner-bg"><img src="assets/donate.png" alt="" width="1456" height="816" loading="lazy"/><div class="cta-banner-overlay"></div></div>
      <div class="cta-banner-content container">
        <h2>Need Legal Help?</h2>
        <p>If you or someone you know needs assistance, our team is ready to help. All services are free and confidential.</p>
        <div class="hero-ctas" style="justify-content:center"><a href="get-help.html" class="btn btn-secondary btn-lg">Get Help Now</a><a href="contact.html" class="btn btn-white btn-lg">Contact Us</a></div>
      </div>
    </section>
"""
    }

pages['programs-immigration.html'] = program_detail(
    slug='imm',
    title='Immigration Program',
    icon='globe', icon_class='indigo',
    desc='Assisting immigrant survivors of crime, refugees, asylum seekers, and families facing deportation with compassionate and effective legal representation.',
    hero_img='programs.png',
    detail_html="""
            <h2>Protecting Immigrant Communities</h2>
            <p>Our Immigration Program provides direct legal representation to immigrants in our community who are survivors of domestic violence, sexual assault, and other violent crimes. We also assist refugees and asylum seekers, immigrant youth and families, and individuals facing removal proceedings.</p>
            <p>Our experienced immigration attorneys handle complex cases with compassion and dedication, guiding clients through every step of the legal process. We also conduct extensive community outreach and education to help community members understand their legal rights and options.</p>
            <p>The Immigration Program office is located at 2117 B University Ave, East Palo Alto, CA 94303.</p>
            <h2>Areas of Practice</h2>
            <ul>
              <li>U visa applications for victims of qualifying crimes</li>
              <li>VAWA self petitions for survivors of domestic violence</li>
              <li>DACA renewal applications and consultations</li>
              <li>Work authorization and employment permits</li>
              <li>Asylum claims and refugee protection</li>
              <li>Removal defense and deportation proceedings</li>
              <li>Special Immigrant Juvenile Status (SIJS)</li>
              <li>T visas for victims of human trafficking</li>
              <li>Family based immigration petitions</li>
              <li>Community education workshops and know your rights presentations</li>
            </ul>
""",
    services_html="""
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="shield" style="width:24px;height:24px"></i></div><h3>Crime Victim Visas</h3><p>U visas and T visas for immigrant survivors of qualifying crimes, providing a pathway to legal status and work authorization.</p></div>
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="heart" style="width:24px;height:24px"></i></div><h3>VAWA Self Petitions</h3><p>Protection for survivors of domestic violence who can petition for immigration relief independently of their abuser.</p></div>
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="file-text" style="width:24px;height:24px"></i></div><h3>DACA &amp; Work Permits</h3><p>Renewal applications for DACA recipients and employment authorization documents for eligible immigrants.</p></div>
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="landmark" style="width:24px;height:24px"></i></div><h3>Removal Defense</h3><p>Representation in immigration court for individuals facing deportation, including bond hearings and merits proceedings.</p></div>
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="globe" style="width:24px;height:24px"></i></div><h3>Asylum &amp; Refugees</h3><p>Legal assistance for those seeking protection from persecution in their home countries, including affirmative and defensive asylum claims.</p></div>
          <div class="card reveal"><div class="card-icon indigo"><i data-lucide="users" style="width:24px;height:24px"></i></div><h3>Community Outreach</h3><p>Know your rights presentations, community workshops, and educational materials to help immigrants understand their legal options.</p></div>
""",
    sidebar_html="""
              <h3>Immigration Program</h3>
              <p>Our immigration attorneys speak English, Spanish, French, and Portuguese. All consultations are free and confidential.</p>
              <div class="sidebar-contact">
                <a href="tel:+16503266440"><i data-lucide="phone" style="width:16px;height:16px"></i> (650) 326 6440</a>
                <a href="mailto:info@clsepa.org"><i data-lucide="mail" style="width:16px;height:16px"></i> info@clsepa.org</a>
                <a href="contact.html"><i data-lucide="map-pin" style="width:16px;height:16px"></i> 2117 B University Ave, East Palo Alto</a>
              </div>
              <div style="margin-top:var(--space-6)"><a href="get-help.html" class="btn btn-primary" style="width:100%">Apply for Help</a></div>
"""
)

pages['programs-housing.html'] = program_detail(
    slug='hsg',
    title='Housing Program',
    icon='home', icon_class='green',
    desc='Defending tenants against evictions, fighting for habitability, and ensuring safe and stable housing for families across our community.',
    hero_img='programs.png',
    detail_html="""
            <h2>Keeping Families in Their Homes</h2>
            <p>For over 15 years, our Housing Program has been a lifeline for tenants in East Palo Alto and the surrounding Bay Area communities. As housing costs continue to rise, our attorneys work tirelessly to ensure that families are not unjustly displaced from their homes.</p>
            <p>We provide full scope legal representation to tenants facing eviction, habitability issues, housing discrimination, and other housing related legal challenges. Our team also represents clients before local rent boards and housing authorities.</p>
            <p>The Housing Program has helped hundreds of families remain in their homes and has recovered thousands of dollars in security deposits, rent overcharges, and damages for habitability violations.</p>
            <h2>Areas of Practice</h2>
            <ul>
              <li>Eviction defense and unlawful detainer representation</li>
              <li>Habitability complaints and repair demands</li>
              <li>Rent board petitions and hearings</li>
              <li>Section 8 voucher issues and termination defense</li>
              <li>Housing discrimination complaints</li>
              <li>Security deposit recovery</li>
              <li>Lease review and tenant counseling</li>
              <li>Relocation assistance claims</li>
              <li>Landlord harassment documentation and legal action</li>
            </ul>
""",
    services_html="""
          <div class="card reveal"><div class="card-icon green"><i data-lucide="shield" style="width:24px;height:24px"></i></div><h3>Eviction Defense</h3><p>Full legal representation for tenants facing unlawful detainer actions, including court appearances, negotiations, and trial advocacy.</p></div>
          <div class="card reveal"><div class="card-icon green"><i data-lucide="wrench" style="width:24px;height:24px"></i></div><h3>Habitability Issues</h3><p>Legal action to compel landlords to make necessary repairs and maintain safe, habitable living conditions for tenants.</p></div>
          <div class="card reveal"><div class="card-icon green"><i data-lucide="file-text" style="width:24px;height:24px"></i></div><h3>Rent Board Petitions</h3><p>Representation before local rent stabilization boards for rent decreases, fair return hearings, and capital improvement pass throughs.</p></div>
          <div class="card reveal"><div class="card-icon green"><i data-lucide="home" style="width:24px;height:24px"></i></div><h3>Section 8 Defense</h3><p>Assistance with voucher termination hearings, housing authority disputes, and portability issues for Section 8 participants.</p></div>
          <div class="card reveal"><div class="card-icon green"><i data-lucide="ban" style="width:24px;height:24px"></i></div><h3>Discrimination Claims</h3><p>Legal assistance for tenants experiencing housing discrimination based on race, national origin, family status, disability, or other protected characteristics.</p></div>
          <div class="card reveal"><div class="card-icon green"><i data-lucide="dollar-sign" style="width:24px;height:24px"></i></div><h3>Security Deposits</h3><p>Recovery of wrongfully withheld security deposits and claims for improper deductions by landlords.</p></div>
""",
    sidebar_html="""
              <h3>Housing Program</h3>
              <p>If you are a tenant facing eviction or housing issues, contact us immediately. Early intervention gives us the best chance to protect your rights.</p>
              <div class="sidebar-contact">
                <a href="tel:+16503266440"><i data-lucide="phone" style="width:16px;height:16px"></i> (650) 326 6440</a>
                <a href="mailto:info@clsepa.org"><i data-lucide="mail" style="width:16px;height:16px"></i> info@clsepa.org</a>
                <a href="contact.html"><i data-lucide="map-pin" style="width:16px;height:16px"></i> 1861 Bay Road, East Palo Alto</a>
              </div>
              <div style="margin-top:var(--space-6)"><a href="get-help.html" class="btn btn-primary" style="width:100%">Apply for Help</a></div>
"""
)

pages['programs-economic.html'] = program_detail(
    slug='econ',
    title='Economic Advancement',
    icon='trending-up', icon_class='amber',
    desc='Empowering clients to attain economic security through consumer protection, fraud prevention, and civil litigation defense.',
    hero_img='programs.png',
    detail_html="""
            <h2>Building Economic Security</h2>
            <p>Our Economic Advancement Program empowers clients to attain and maintain economic security. We protect community members from consumer fraud, predatory lending, debt collection abuse, identity theft, and wage theft.</p>
            <p>Many of our clients are targeted by scammers and predatory businesses precisely because they are immigrants or low income individuals. Our attorneys fight back on their behalf, recovering lost funds and holding bad actors accountable.</p>
            <p>We also provide community education on financial literacy, scam prevention, and understanding your rights as a consumer and worker.</p>
            <h2>Areas of Practice</h2>
            <ul>
              <li>Consumer fraud and deceptive business practices</li>
              <li>Debt collection defense and harassment claims</li>
              <li>Identity theft recovery and credit restoration</li>
              <li>Wage theft and unpaid wages claims</li>
              <li>Workers' rights and employment protections</li>
              <li>General civil litigation defense</li>
              <li>Small claims court assistance</li>
              <li>Financial literacy workshops and community education</li>
              <li>Tax related fraud and scam recovery</li>
            </ul>
""",
    services_html="""
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="alert-triangle" style="width:24px;height:24px"></i></div><h3>Consumer Fraud</h3><p>Legal action against fraudulent businesses, scammers, and predatory lenders who target vulnerable community members.</p></div>
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="file-text" style="width:24px;height:24px"></i></div><h3>Debt Collection Defense</h3><p>Protection against unfair debt collection practices, including harassment, false claims, and violations of consumer protection laws.</p></div>
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="lock" style="width:24px;height:24px"></i></div><h3>Identity Theft Recovery</h3><p>Comprehensive assistance with identity theft cases, including credit restoration, fraud alerts, and legal action against perpetrators.</p></div>
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="dollar-sign" style="width:24px;height:24px"></i></div><h3>Wage Theft Claims</h3><p>Recovery of unpaid wages, overtime, and other compensation owed to workers by employers who violate labor laws.</p></div>
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="briefcase" style="width:24px;height:24px"></i></div><h3>Workers' Rights</h3><p>Legal assistance for workers facing retaliation, unsafe conditions, or violations of employment protections.</p></div>
          <div class="card reveal"><div class="card-icon amber"><i data-lucide="users" style="width:24px;height:24px"></i></div><h3>Community Education</h3><p>Workshops on financial literacy, scam prevention, and understanding your rights as a consumer and worker.</p></div>
""",
    sidebar_html="""
              <h3>Economic Advancement</h3>
              <p>If you have been the victim of fraud, identity theft, or unfair business practices, contact us for a free consultation.</p>
              <div class="sidebar-contact">
                <a href="tel:+16503266440"><i data-lucide="phone" style="width:16px;height:16px"></i> (650) 326 6440</a>
                <a href="mailto:info@clsepa.org"><i data-lucide="mail" style="width:16px;height:16px"></i> info@clsepa.org</a>
                <a href="contact.html"><i data-lucide="map-pin" style="width:16px;height:16px"></i> 1861 Bay Road, East Palo Alto</a>
              </div>
              <div style="margin-top:var(--space-6)"><a href="get-help.html" class="btn btn-primary" style="width:100%">Apply for Help</a></div>
"""
)

# ==================== GET-HELP.HTML ====================
pages['get-help.html'] = {
  'title': 'Get Legal Help | Apply for Free Services | CLSEPA',
  'desc': 'Learn how to apply for free legal services at CLSEPA. We provide assistance in immigration, housing, and economic advancement.',
  'extra_head': '',
  'body': """
    <section class="page-hero" aria-labelledby="help-hero-h">
      <div class="page-hero-bg"><img src="assets/gethelp.png" alt="Community members at the CLSEPA reception desk" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="hand-helping" style="width:16px;height:16px"></i> We Are Here for You</div>
        <h1 id="help-hero-h">Get Legal Help</h1>
        <p class="hero-sub">Our services are free, confidential, and available in English, Spanish, French, and Portuguese. Here is how to get started.</p>
      </div>
    </section>

    <!-- STEPS -->
    <section class="section" aria-labelledby="steps-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="list-checks" style="width:16px;height:16px"></i> The Process</span>
          <h2 id="steps-h" class="section-title">Three Simple Steps</h2>
          <p class="section-desc">Getting free legal help is easy. Our team is here to guide you through every step of the process.</p>
        </div>
        <div class="grid-3">
          <div class="step reveal"><div class="step-num">1</div><h3>Call or Visit</h3><p>Call us at (650) 326 6440 or visit our office at 1861 Bay Road, East Palo Alto. Walk ins are welcome during business hours.</p></div>
          <div class="step reveal"><div class="step-num">2</div><h3>Free Consultation</h3><p>Our attorneys will review your situation at no cost and determine what legal assistance you may qualify for.</p></div>
          <div class="step reveal"><div class="step-num">3</div><h3>Get Representation</h3><p>We will provide advice, brief services, or full legal representation depending on your specific needs and circumstances.</p></div>
        </div>
        <div style="text-align:center;margin-top:var(--space-10)" class="reveal">
          <a href="tel:+16503266440" class="btn btn-primary btn-lg"><i data-lucide="phone" style="width:20px;height:20px"></i> Call (650) 326 6440</a>
        </div>
      </div>
    </section>

    <!-- ELIGIBILITY -->
    <section class="section section-alt" aria-labelledby="elig-h">
      <div class="container" style="max-width:var(--content-default)">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="check-circle" style="width:16px;height:16px"></i> Eligibility</span>
          <h2 id="elig-h" class="section-title">Who Qualifies for Services</h2>
        </div>
        <div class="detail-section reveal">
          <p>CLSEPA provides free legal services to low income residents of East Palo Alto and surrounding communities in San Mateo and Santa Clara counties. Eligibility is determined during your initial consultation based on income, legal issue, and available program capacity.</p>
          <h2>General Requirements</h2>
          <ul>
            <li>You must live in or have a legal issue connected to our service area (San Mateo or Santa Clara County)</li>
            <li>You must meet our income eligibility guidelines (generally at or below 200% of the federal poverty level)</li>
            <li>Your legal issue must fall within one of our three program areas: immigration, housing, or economic advancement</li>
            <li>You must not have other legal representation for the same matter</li>
          </ul>
          <p>If we cannot take your case, we will refer you to other legal aid organizations that may be able to assist you.</p>
          <h2>What to Bring to Your Appointment</h2>
          <ul>
            <li>Government issued identification (if available)</li>
            <li>Any documents related to your legal issue (court papers, letters, leases, etc.)</li>
            <li>Proof of income (pay stubs, benefit letters, tax returns)</li>
            <li>Contact information for any opposing parties or their attorneys</li>
            <li>A timeline of events related to your legal issue</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- FAQ -->
    <section class="section" aria-labelledby="faq-h">
      <div class="container" style="max-width:var(--content-default)">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="help-circle" style="width:16px;height:16px"></i> Common Questions</span>
          <h2 id="faq-h" class="section-title">Frequently Asked Questions</h2>
        </div>
        <div class="detail-section reveal">
          <h2>Is there a cost for your services?</h2>
          <p>No. All of our legal services are completely free of charge. CLSEPA is a nonprofit organization funded by grants and donations.</p>
          <h2>What languages do you serve?</h2>
          <p>Our staff provides services in English, Spanish, French, and Portuguese.</p>
          <h2>Do I need to be a U.S. citizen to get help?</h2>
          <p>No. We serve all community members regardless of immigration status. Your information is kept strictly confidential.</p>
          <h2>How long does the process take?</h2>
          <p>Timelines vary depending on the type of case. Simple matters may be resolved in weeks, while complex immigration or housing cases may take months or longer. Your attorney will discuss expected timelines during your consultation.</p>
          <h2>Can I get help if I live outside East Palo Alto?</h2>
          <p>Yes. While we prioritize East Palo Alto residents, we serve clients throughout San Mateo and Santa Clara counties.</p>
        </div>
      </div>
    </section>
"""
}

# ==================== DONATE.HTML ====================
pages['donate.html'] = {
  'title': 'Donate | Support Community Legal Services | CLSEPA',
  'desc': 'Support CLSEPA with a tax deductible donation. Your gift provides free legal services to families in East Palo Alto.',
  'extra_head': '',
  'body': """
    <section class="page-hero" aria-labelledby="don-hero-h">
      <div class="page-hero-bg"><img src="assets/donate.png" alt="Family looking toward a hopeful future" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="heart" style="width:16px;height:16px"></i> Make a Difference</div>
        <h1 id="don-hero-h">Support Our Mission</h1>
        <p class="hero-sub">Your generous donation helps us provide free legal services to families and individuals who cannot afford an attorney. Every dollar counts.</p>
      </div>
    </section>

    <!-- DONATE AMOUNTS -->
    <section class="section" aria-labelledby="give-h">
      <div class="container" style="max-width:var(--content-default);text-align:center">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="gift" style="width:16px;height:16px"></i> Give Today</span>
          <h2 id="give-h" class="section-title">Choose Your Impact</h2>
          <p class="section-desc">Select an amount below or make a custom donation. All gifts are tax deductible.</p>
        </div>
        <div class="donate-amounts reveal">
          <button class="donate-amt" data-amount="25">$25</button>
          <button class="donate-amt" data-amount="50">$50</button>
          <button class="donate-amt active" data-amount="100">$100</button>
          <button class="donate-amt" data-amount="250">$250</button>
          <button class="donate-amt" data-amount="500">$500</button>
          <button class="donate-amt" data-amount="1000">$1,000</button>
        </div>
        <div class="reveal">
          <a href="https://clsepa.org/join_us/donate/" target="_blank" rel="noopener noreferrer" class="btn btn-secondary btn-lg"><i data-lucide="heart" style="width:20px;height:20px"></i> Donate Now</a>
        </div>
      </div>
    </section>

    <!-- IMPACT OF GIVING -->
    <section class="section section-alt" aria-labelledby="why-h">
      <div class="container">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="sparkles" style="width:16px;height:16px"></i> Your Impact</span>
          <h2 id="why-h" class="section-title">What Your Gift Makes Possible</h2>
        </div>
        <div class="grid-3">
          <div class="card reveal" style="text-align:center"><div class="card-icon indigo" style="margin-inline:auto"><i data-lucide="globe" style="width:24px;height:24px"></i></div><h3>$50</h3><p>Covers the cost of filing a critical immigration document that can change a family's future.</p></div>
          <div class="card reveal" style="text-align:center"><div class="card-icon green" style="margin-inline:auto"><i data-lucide="home" style="width:24px;height:24px"></i></div><h3>$250</h3><p>Helps a tenant facing eviction receive full legal representation and stay in their home.</p></div>
          <div class="card reveal" style="text-align:center"><div class="card-icon amber" style="margin-inline:auto"><i data-lucide="shield" style="width:24px;height:24px"></i></div><h3>$1,000</h3><p>Sponsors a complete legal case from start to finish, transforming a client's life.</p></div>
        </div>
      </div>
    </section>

    <!-- OTHER WAYS TO GIVE -->
    <section class="section" aria-labelledby="ways-h">
      <div class="container" style="max-width:var(--content-default)">
        <div class="section-header centered reveal">
          <span class="section-label"><i data-lucide="hand-helping" style="width:16px;height:16px"></i> More Ways to Give</span>
          <h2 id="ways-h" class="section-title">Other Ways to Support CLSEPA</h2>
        </div>
        <div class="detail-section reveal">
          <h2>Mail a Check</h2>
          <p>Make checks payable to Community Legal Services in East Palo Alto and mail to:<br>1861 Bay Road, East Palo Alto, CA 94303</p>
          <h2>Planned Giving</h2>
          <p>Designate CLSEPA as a beneficiary in your will, bequest, life insurance, IRA, or other planned giving vehicles. Contact us at development@clsepa.org to learn more.</p>
          <h2>Volunteer Your Time</h2>
          <p>We welcome volunteer attorneys, paralegals, law students, and community volunteers. Contact us at info@clsepa.org for volunteer opportunities.</p>
          <h2>Donate Your Vehicle</h2>
          <p>Turn your unwanted vehicle into a tax deduction and support free legal services. Contact us for details.</p>
          <p style="margin-top:var(--space-6);font-weight:600;color:var(--color-text)">Tax Identification Number: 22 3866910</p>
        </div>
      </div>
    </section>
"""
}

# ==================== CONTACT.HTML ====================
pages['contact.html'] = {
  'title': 'Contact Us | CLSEPA Office Locations',
  'desc': 'Contact Community Legal Services in East Palo Alto. Find office locations, phone numbers, and email addresses.',
  'extra_head': '',
  'body': """
    <section class="page-hero" aria-labelledby="con-hero-h">
      <div class="page-hero-bg"><img src="assets/contact.png" alt="CLSEPA office building exterior" width="1456" height="816" loading="eager"/><div class="page-hero-overlay"></div></div>
      <div class="page-hero-content container">
        <div class="hero-badge"><i data-lucide="map-pin" style="width:16px;height:16px"></i> Reach Out</div>
        <h1 id="con-hero-h">Contact Us</h1>
        <p class="hero-sub">Whether you need legal assistance or want to volunteer, we would love to hear from you.</p>
      </div>
    </section>

    <!-- CONTACT GRID -->
    <section class="section" aria-labelledby="con-info-h">
      <div class="container">
        <div class="grid-2" style="gap:var(--space-12)">
          <!-- Info -->
          <div>
            <h2 id="con-info-h" class="section-title reveal">Our Offices</h2>
            <div style="display:flex;flex-direction:column;gap:var(--space-6)">
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="map-pin" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Main Office</div><div class="contact-detail">1861 Bay Road<br>East Palo Alto, CA 94303</div></div>
              </div>
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="map" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Immigration Program Office</div><div class="contact-detail">2117 B University Ave<br>East Palo Alto, CA 94303</div></div>
              </div>
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="building" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Mountain View Office</div><div class="contact-detail">465 Fairchild Dr, Suite 112<br>Mountain View, CA 94043</div></div>
              </div>
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="building" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Redwood City Office</div><div class="contact-detail">900 Veterans Blvd, Suite 430<br>Redwood City, CA 94063</div></div>
              </div>
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="phone" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Phone</div><div class="contact-detail"><a href="tel:+16503266440">(650) 326 6440</a></div></div>
              </div>
              <div class="contact-item reveal">
                <div class="contact-icon"><i data-lucide="mail" style="width:20px;height:20px"></i></div>
                <div><div class="contact-label">Email</div><div class="contact-detail"><a href="mailto:info@clsepa.org">info@clsepa.org</a></div></div>
              </div>
            </div>
          </div>

          <!-- Form -->
          <div>
            <h2 class="section-title reveal">Send a Message</h2>
            <form class="form reveal" onsubmit="event.preventDefault();var b=this.querySelector('button');b.textContent='Sent! We will be in touch.';b.style.background='var(--color-accent)';setTimeout(()=>{b.innerHTML='<i data-lucide=&quot;send&quot; style=&quot;width:20px;height:20px&quot;></i> Send Message';b.style.background='';this.reset();if(window.lucide)lucide.createIcons()},3000)">
              <div class="form-row">
                <div class="form-group"><label for="fn">First Name</label><input type="text" id="fn" required/></div>
                <div class="form-group"><label for="ln">Last Name</label><input type="text" id="ln" required/></div>
              </div>
              <div class="form-row">
                <div class="form-group"><label for="em">Email</label><input type="email" id="em" required/></div>
                <div class="form-group"><label for="ph">Phone</label><input type="tel" id="ph"/></div>
              </div>
              <div class="form-group">
                <label for="subj">Subject</label>
                <select id="subj"><option value="">Select a topic</option><option>I Need Legal Help</option><option>Immigration Services</option><option>Housing Services</option><option>Economic Advancement</option><option>Volunteer Opportunities</option><option>Donations and Giving</option><option>Other Inquiry</option></select>
              </div>
              <div class="form-group"><label for="msg">Message</label><textarea id="msg" rows="4" required></textarea></div>
              <button type="submit" class="btn btn-primary btn-lg" style="width:100%"><i data-lucide="send" style="width:20px;height:20px"></i> Send Message</button>
            </form>
          </div>
        </div>
      </div>
    </section>

    <!-- MAP PLACEHOLDER -->
    <section class="section section-alt" style="text-align:center">
      <div class="container">
        <div class="reveal" style="background:var(--color-bg);border:1px solid var(--color-divider);border-radius:var(--radius-xl);overflow:hidden">
          <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3164.567!2d-122.143!3d37.459!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x808fb7a4a5e0d131%3A0x6e7a0b7fdd52dd4!2s1861+Bay+Rd%2C+East+Palo+Alto%2C+CA+94303!5e0!3m2!1sen!2sus!4v1" width="100%" height="400" style="border:0;display:block" allowfullscreen loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map showing CLSEPA main office location"></iframe>
        </div>
      </div>
    </section>
"""
}

# ==================== WRITE ALL FILES ====================
for filename, data in pages.items():
    html = HEAD.format(
        title=data['title'],
        desc=data['desc'],
        extra_head=data.get('extra_head', '')
    ) + data['body'] + FOOT
    path = os.path.join(DIR, filename)
    with open(path, 'w') as f:
        f.write(html)
    print(f"  Wrote {filename} ({len(html):,} bytes)")

print(f"\nDone: {len(pages)} pages generated.")
