import { useEffect, useMemo, useState } from "react";
import "./style.css";

const API = "http://127.0.0.1:8000";

const demoJobs = [
  { id: "demo-1", company: "Microsoft", title: "AI / ML Intern", sector: "Artificial Intelligence", location: "Bengaluru", stipend: 18000, duration: "3 months", compatibility_score: 94, matched_skills: ["Python", "Machine Learning"], description: "Work with data and engineering teams to prototype intelligent features and evaluate machine learning models.", explanation: ["Strong match with your Python and machine learning skills", "Your preferred location is available", "Role aligns with your AI interests"] },
  { id: "demo-2", company: "Google", title: "Data Analytics Intern", sector: "Data & Analytics", location: "Remote", stipend: 15000, duration: "6 months", compatibility_score: 89, matched_skills: ["Python", "Data Analysis"], description: "Explore datasets, build dashboards and communicate actionable insights to product teams.", explanation: ["Your analytical skills match the role", "Remote work matches your preference"] },
  { id: "demo-3", company: "Adobe", title: "Frontend Developer Intern", sector: "Technology", location: "Bengaluru", stipend: 12000, duration: "3 months", compatibility_score: 82, matched_skills: ["HTML", "CSS", "JavaScript"], description: "Build responsive interfaces and collaborate with designers and developers on web experiences.", explanation: ["Matched frontend skills", "Location preference is compatible"] },
  { id: "demo-4", company: "Amazon", title: "Software Development Intern", sector: "Software Engineering", location: "Hyderabad", stipend: 20000, duration: "6 months", compatibility_score: 77, matched_skills: ["C++", "Problem Solving"], description: "Contribute to software components, write maintainable code and work through engineering problems.", explanation: ["C++ is relevant to the role", "Strong general software engineering fit"] },
  { id: "demo-5", company: "NVIDIA", title: "Computer Vision Intern", sector: "Artificial Intelligence", location: "Bengaluru", stipend: 22000, duration: "4 months", compatibility_score: 74, matched_skills: ["Python", "Deep Learning"], description: "Experiment with computer vision models and help evaluate performance on real-world datasets.", explanation: ["AI interests align with this role", "Python skill overlap"] },
  { id: "demo-6", company: "Deloitte", title: "Business Analyst Intern", sector: "Consulting", location: "Mumbai", stipend: 10000, duration: "2 months", compatibility_score: 68, matched_skills: ["Data Analysis"], description: "Support research, prepare reports and translate business questions into structured analysis.", explanation: ["Interest in analytics is relevant"] },
];

const initialProfile = {
  name: "Krishna Vaid",
  degree: "B.E.",
  branch: "AIML",
  skills: "Python, C++, Machine Learning, HTML, CSS",
  interests: "artificial intelligence, data analytics",
  preferred_location: "Bengaluru",
  min_stipend: "0",
};

function Icon({ name, size = 18 }) {
  const paths = {
    search: <><circle cx="10.8" cy="10.8" r="6.8"/><path d="m16 16 4.5 4.5"/></>,
    mail: <><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></>,
    bell: <><path d="M18 9a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9"/><path d="M10 21h4"/></>,
    user: <><circle cx="12" cy="8" r="3.5"/><path d="M5 21a7 7 0 0 1 14 0"/></>,
    bookmark: <path d="M6 4h12v17l-6-4-6 4V4Z"/>,
    file: <><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></>,
    calendar: <><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></>,
    clock: <><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></>,
    settings: <><circle cx="12" cy="12" r="3"/><path d="m19.4 15 .1.1 1.4 1.1-1.4 2.4-1.7-.6a8 8 0 0 1-1.8 1l-.3 1.8h-2.8l-.3-1.8a8 8 0 0 1-1.8-1l-1.7.6-1.4-2.4 1.4-1.1a7 7 0 0 1 0-2l-1.4-1.1 1.4-2.4 1.7.6a8 8 0 0 1 1.8-1l.3-1.8h2.8l.3 1.8a8 8 0 0 1 1.8 1l1.7-.6 1.4 2.4-1.4 1.1a7 7 0 0 1 0 2Z"/></>,
    pin: <><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></>,
    arrow: <><path d="M5 12h14M13 6l6 6-6 6"/></>,
    check: <path d="m5 12 4 4L19 6"/>,
    sliders: <><path d="M4 7h16M4 17h16"/><circle cx="9" cy="7" r="2"/><circle cx="15" cy="17" r="2"/></>,
    spark: <><path d="m12 2 1.9 6.1L20 10l-6.1 1.9L12 18l-1.9-6.1L4 10l6.1-1.9L12 2Z"/><path d="m19 15 .8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8L19 15Z"/></>,
    briefcase: <><rect x="3" y="7" width="18" height="14" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12h18"/></>,
    menu: <><path d="M4 6h16M4 12h16M4 18h16"/></>,
  };
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{paths[name] || paths.spark}</svg>;
}

const companyInitial = (name = "?") => name.trim().charAt(0).toUpperCase();

function App() {
  const [profile, setProfile] = useState(initialProfile);
  const [online, setOnline] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [results, setResults] = useState([]);
  const [eligibleCount, setEligibleCount] = useState(0);
  const [profileId, setProfileId] = useState(null);
  const [query, setQuery] = useState("");
  const [locationFilter, setLocationFilter] = useState("Any location");
  const [sectorFilter, setSectorFilter] = useState("All sectors");
  const [saved, setSaved] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [activeNav, setActiveNav] = useState("Find Internships");
  const [usingDemo, setUsingDemo] = useState(false);

  useEffect(() => {
    fetch(`${API}/api/health`).then(r => { if (!r.ok) throw new Error(); return r.json(); })
      .then(() => setOnline(true)).catch(() => setOnline(false));
  }, []);

  const update = e => setProfile({ ...profile, [e.target.name]: e.target.value });
  const jobs = useMemo(() => {
    const source = results.length ? results : (usingDemo ? demoJobs : []);
    return source.filter(job => {
      const text = `${job.title} ${job.company} ${job.sector} ${job.description} ${(job.matched_skills || []).join(" ")}`.toLowerCase();
      const q = query.trim().toLowerCase();
      const locationOK = locationFilter === "Any location" || (job.location || "").toLowerCase().includes(locationFilter.toLowerCase());
      const sectorOK = sectorFilter === "All sectors" || (job.sector || "").toLowerCase().includes(sectorFilter.toLowerCase());
      return (!q || text.includes(q)) && locationOK && sectorOK;
    });
  }, [results, usingDemo, query, locationFilter, sectorFilter]);

  const updateMatches = async e => {
    e?.preventDefault();
    setLoading(true); setError(""); setSelectedJob(null);
    const payload = {
      ...profile,
      skills: profile.skills.split(",").map(x => x.trim()).filter(Boolean),
      interests: profile.interests.split(",").map(x => x.trim()).filter(Boolean),
      min_stipend: Number(profile.min_stipend || 0),
    };
    try {
      const response = await fetch(`${API}/api/recommend`, {
        method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail || data));
      setResults(data.recommendations || []);
      setEligibleCount(data.eligible_count || 0);
      setProfileId(data.profile_id);
      setUsingDemo(false);
      window.setTimeout(() => document.querySelector(".results-area")?.scrollIntoView({ behavior: "smooth", block: "start" }), 80);
    } catch (err) {
      setError(`Could not connect to the recommendation API: ${err.message}`);
    } finally { setLoading(false); }
  };

  const loadDemo = () => {
    setResults([]); setUsingDemo(true); setEligibleCount(demoJobs.length); setError("");
    setActiveNav("Find Internships");
  };

  const toggleSaved = id => setSaved(old => old.includes(id) ? old.filter(x => x !== id) : [...old, id]);

  return (
    <div className="talent-app">
      <div className="dashboard-shell">
        <header className="top-nav">
          <a className="logo" href="#" onClick={e => e.preventDefault()}><span className="logo-orb">i</span><span>intern<span className="logo-light">entry</span></span></a>
          <nav className="main-nav">
            {["Find Internships"].map(item =>
              <button key={item} className="nav-active" onClick={() => { setActiveNav(item); window.scrollTo({ top: 0, behavior: "smooth" }); }}>{item}</button>
            )}
          </nav>
          <div className="nav-actions">
            <span className="header-status"><i className="status-dot online" /> RECOMMENDER ONLINE</span>
            <button className="avatar" title="Student profile">K</button>
          </div>
        </header>

        <main className="dashboard-content">
          <section className="welcome-row">
            <div>
              <div className="tiny-kicker">YOUR NEXT OPPORTUNITY STARTS HERE</div>
              <h1>Welcome back, <span>{profile.name.trim().split(" ")[0] || "Student"}</span></h1>
              <div className="welcome-stats">
                <span><b>{jobs.length || 0}</b> opportunities shown</span>
                <i/>
                <span><b>{results.length ? "Personalised" : "Ready"}</b> match status</span>
                <i/>
                <span><b>{online ? "Connected" : "Offline"}</b> recommendation API</span>
              </div>
            </div>
            <div className="welcome-tag"><span className={online ? "status-dot online" : "status-dot"}/>{online ? "ENGINE CONNECTED" : "DEMO MODE AVAILABLE"}</div>
          </section>

          <form className="search-panel" onSubmit={e => e.preventDefault()}>
            <label className="search-field keyword-field"><span>Internship title / Keywords</span><div className="input-wrap"><Icon name="search" size={15}/><input value={query} onChange={e => setQuery(e.target.value)} placeholder="e.g. AI Intern, Data Analyst"/></div></label>
            <label className="search-field"><span>Location</span><select value={locationFilter} onChange={e => setLocationFilter(e.target.value)}><option>Any location</option><option>Bengaluru</option><option>Remote</option><option>Hyderabad</option><option>Mumbai</option><option>Chennai</option></select></label>
            <label className="search-field"><span>Sector</span><select value={sectorFilter} onChange={e => setSectorFilter(e.target.value)}><option>All sectors</option><option>Artificial Intelligence</option><option>Data</option><option>Technology</option><option>Software</option><option>Consulting</option></select></label>
            <label className="search-field"><span>Qualification</span><select value={profile.degree} name="degree" onChange={update}><option>B.E.</option><option>B.Tech</option><option>B.Com</option><option>Any</option></select></label>
            <button className="search-button" type="button" onClick={() => { if (!results.length && !usingDemo) loadDemo(); }}>{<Icon name="search" size={15}/>} Search</button>
          </form>

          <div className="dashboard-grid">
            <aside className="left-column">
              <section className="profile-card">
                <div className="profile-card-head"><span className="card-overline">YOUR PROFILE</span><span className="profile-step">01 / 01</span></div>
                <h2>Let AI find your<br/><em>ideal internship.</em></h2>
                <p className="muted">Add your details to get matched with relevant opportunities.</p>
                <form className="profile-form" onSubmit={updateMatches}>
                  <label>Full name<input name="name" value={profile.name} onChange={update} placeholder="Your name" required/></label>
                  <div className="two-fields">
                    <label>Degree<select name="degree" value={profile.degree} onChange={update}><option>B.E.</option><option>B.Tech</option><option>B.Com</option><option>Any</option></select></label>
                    <label>Branch<select name="branch" value={profile.branch} onChange={update}><option>AIML</option><option>CSE</option><option>ISE</option><option>ECE</option><option>EEE</option><option>Any</option></select></label>
                  </div>
                  <label>Skills <small>SEPARATE WITH COMMAS</small><textarea rows="2" name="skills" value={profile.skills} onChange={update}/></label>
                  <label>Interests<input name="interests" value={profile.interests} onChange={update}/></label>
                  <div className="two-fields">
                    <label>Preferred location<select name="preferred_location" value={profile.preferred_location} onChange={update}><option>Bengaluru</option><option>Remote</option><option>Hyderabad</option><option>Mumbai</option><option>Chennai</option><option>Pune</option><option>Any</option></select></label>
                    <label>Min. stipend (₹)<input type="number" min="0" name="min_stipend" value={profile.min_stipend} onChange={update}/></label>
                  </div>
                  <button className="match-button" disabled={loading || !online}>{loading ? "Finding matches..." : "Get Matched"} <Icon name="arrow" size={15}/></button>
                  {!online && <button type="button" className="demo-button" onClick={loadDemo}>Preview with sample internships</button>}
                  {error && <div className="error-text">{error}</div>}
                </form>
                <div className="privacy-note"><Icon name="check" size={13}/> Demo profile · not an official PMIS account</div>
              </section>

              <section className="filter-card">
                <div className="card-overline">REFINE YOUR SEARCH</div>
                <h3>Filters</h3>
                <label>Company / Industry<select value={sectorFilter} onChange={e => setSectorFilter(e.target.value)}><option>All sectors</option><option>Artificial Intelligence</option><option>Data</option><option>Technology</option><option>Software</option><option>Consulting</option></select></label>
                <label>Work location<select value={locationFilter} onChange={e => setLocationFilter(e.target.value)}><option>Any location</option><option>Bengaluru</option><option>Remote</option><option>Hyderabad</option><option>Mumbai</option><option>Chennai</option></select></label>
                <label>Minimum stipend <span className="filter-value">₹{Number(profile.min_stipend || 0).toLocaleString("en-IN")}</span></label>
                <input className="range-input" type="range" min="0" max="30000" step="1000" value={profile.min_stipend} onChange={e => setProfile({...profile,min_stipend:e.target.value})}/>
                <div className="range-labels"><span>₹0</span><span>₹30,000+</span></div>
                <button className="clear-filter" onClick={() => {setQuery("");setLocationFilter("Any location");setSectorFilter("All sectors");setProfile({...profile,min_stipend:"0"});}}>Clear all filters</button>
              </section>
            </aside>

            <section className="results-area">
              <div className="results-toolbar">
                <div><div className="card-overline">CURATED FOR YOUR PROFILE</div><h2>Internship opportunities</h2><p>{usingDemo ? "Showing illustrative sample opportunities" : results.length ? "Ranked using your profile compatibility" : "Explore a sample or generate personalised recommendations."}</p></div>
                <div className="sort-control"><span>{jobs.length} RESULTS</span><select aria-label="Sort opportunities"><option>Best match</option><option>Newest</option><option>Stipend: high to low</option></select></div>
              </div>
              <div className="result-summary">
                <div><span className="summary-icon"><Icon name="briefcase" size={17}/></span><b>{results.length ? eligibleCount : jobs.length}</b><small>Eligible roles</small></div>
                <div><span className="summary-icon purple"><Icon name="spark" size={17}/></span><b>{jobs.length}</b><small>Shown here</small></div>
                <div><span className="summary-icon green"><Icon name="bookmark" size={17}/></span><b>{saved.length}</b><small>Saved roles</small></div>
              </div>
              {loading ? (
                <div className="job-grid loading-grid" aria-label="Loading recommendations">
                  {Array.from({ length: 6 }).map((_, i) => <div className="job-skeleton" key={i}>
                    <div className="skeleton-line skeleton-logo" />
                    <div className="skeleton-line skeleton-short" />
                    <div className="skeleton-line skeleton-title" />
                    <div className="skeleton-line skeleton-wide" />
                    <div className="skeleton-line skeleton-wide" />
                    <div className="skeleton-line skeleton-button" />
                  </div>)}
                </div>
              ) : jobs.length === 0 ? (
                <div className="empty-results"><div className="empty-symbol"><Icon name="search" size={27}/></div><h3>No internships to show yet</h3><p>Generate personalised matches or load sample opportunities to preview the dashboard.</p><button onClick={loadDemo}>Load sample internships</button></div>
              ) : (
                <div className="job-grid">
                  {jobs.map((job, index) => <article className="job-card" key={job.id || `${job.company}-${index}`} style={{"--delay":`${index*65}ms`}}>
                    <div className="job-card-top"><div className={`company-logo logo-${index%6}`}>{companyInitial(job.company)}</div><span className="date-pill">{usingDemo ? "DEMO ROLE" : "TOP MATCH"}</span><button className={`save-button ${saved.includes(job.id) ? "is-saved" : ""}`} onClick={() => toggleSaved(job.id)} aria-label="Save internship"><Icon name="bookmark" size={16}/></button></div>
                    <div className="company-name">{job.company || "Company"} <span className="verified"><Icon name="check" size={10}/></span></div>
                    <h3>{job.title}</h3>
                    <div className="job-subtitle">{job.sector || "Internship opportunity"}</div>
                    <div className="job-tags"><span>{job.location || "Location flexible"}</span><span>{job.duration || "Duration varies"}</span></div>
                    <div className="stipend-row"><b>₹{Number(job.stipend || 0).toLocaleString("en-IN")}</b><span>/ month</span><strong>{job.compatibility_score ?? "—"}% <small>match</small></strong></div>
                    <div className="card-bottom"><span><Icon name="pin" size={13}/>{job.location || "Flexible"}</span><button onClick={() => setSelectedJob(job)}>Details <Icon name="arrow" size={13}/></button></div>
                  </article>)}
                </div>
              )}
              {usingDemo && <div className="demo-disclaimer">DEMO DATA — These are illustrative sample internships for interface demonstration, not verified live vacancies.</div>}
              {profileId && <div className="profile-saved"><Icon name="check" size={13}/> Profile saved · Reference #{profileId}</div>}
            </section>
          </div>

          <div className="bottom-note"><span><Icon name="spark" size={15}/> HOW THE MATCHING ENGINE WORKS</span><p>Eligibility filtering → skill overlap → TF-IDF text similarity → weighted hybrid ranking → explainable recommendations.</p><small>Academic prototype · Compatibility scores are not probabilities of selection.</small></div>
          <footer><b>intern<span>entry</span><sup>AI</sup></b><span>AI-BASED INTERNSHIP RECOMMENDATION ENGINE</span><span>ACADEMIC PROTOTYPE · 2026</span></footer>
        </main>
      </div>

      <div className={`modal-backdrop ${selectedJob ? "visible" : ""}`} onClick={() => setSelectedJob(null)}>
        {selectedJob && <div className="job-modal" onClick={e => e.stopPropagation()}>
          <button className="modal-close" onClick={() => setSelectedJob(null)}>×</button>
          <div className="card-overline">INTERNSHIP DETAILS</div><div className="modal-company">{companyInitial(selectedJob.company)} <span>{selectedJob.company}</span></div>
          <h2>{selectedJob.title}</h2><p>{selectedJob.description}</p>
          <div className="modal-stats"><span><b>₹{Number(selectedJob.stipend || 0).toLocaleString("en-IN")}</b><small>Monthly stipend</small></span><span><b>{selectedJob.location}</b><small>Location</small></span><span><b>{selectedJob.duration}</b><small>Duration</small></span></div>
          <h4>Why this matches</h4><ul>{(selectedJob.explanation || []).map((x,i)=><li key={i}>{x}</li>)}</ul>
          <button className="match-button" onClick={() => toggleSaved(selectedJob.id)}>{saved.includes(selectedJob.id) ? "Remove saved internship" : "Save internship"} <Icon name="bookmark" size={15}/></button>
        </div>}
      </div>
    </div>
  );
}

export default App;
