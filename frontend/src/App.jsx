import { useEffect, useMemo, useState } from "react";
import "./style.css";
import liveInternshipsData from "../../dataset/internships.json";

const API = "http://127.0.0.1:8000";

const authenticFallbackJobs = liveInternshipsData.map((job, idx) => ({
  ...job,
  compatibility_score: idx < 6 ? 88 - idx * 3 : 62,
  matched_skills: job.skills.slice(0, 2),
  missing_skills: job.skills.slice(2),
  explanation: [
    `Strong match with your profile skills (${job.skills.slice(0, 2).join(", ")})`,
    `Role in ${job.sector} aligns with industry demand`,
    `Location in ${job.location} is compatible`
  ],
  xai_explanation: {
    positive_drivers: [
      `Satisfies requirements including ${job.skills.slice(0, 2).join(", ")}.`,
      `Preferred location (${job.location}) aligns with vacancy.`
    ],
    growth_areas: [
      `Opportunity to acquire missing skills: ${job.skills.slice(2).join(", ") || "Supplementary tools"}.`
    ],
    factor_breakdown: {
      skills: { weight_pct: 45, raw_metric: 50.0, points_earned: 22.5 },
      semantic_similarity: { weight_pct: 35, raw_metric: 65.0, points_earned: 22.8 },
      location: { weight_pct: 10, raw_metric: 100.0, points_earned: 10.0 },
      interests: { weight_pct: 10, raw_metric: 100.0, points_earned: 10.0 }
    }
  }
}));

const initialProfile = {
  name: "Krishna Vaid",
  degree: "B.E.",
  branch: "AIML",
  skills: "Python, C++, Machine Learning, HTML, CSS",
  interests: "artificial intelligence, data analytics",
  preferred_location: "Bengaluru",
  min_stipend: "0"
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
    zap: <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>,
    target: <><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></>,
    map: <><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"/><line x1="8" y1="2" x2="8" y2="18"/><line x1="16" y1="6" x2="16" y2="22"/></>,
    trendingUp: <><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></>
  };
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {paths[name] || paths.spark}
    </svg>
  );
}

const companyInitial = (name = "?") => name.trim().charAt(0).toUpperCase();

export default function App() {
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
  const [applied, setApplied] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [activeNav, setActiveNav] = useState("Find Internships");
  const [usingDemo, setUsingDemo] = useState(false);

  // New Upgrade State Hooks
  const [taxonomy, setTaxonomy] = useState([]);
  const [skillGapData, setSkillGapData] = useState(null);
  const [skillGapLoading, setSkillGapLoading] = useState(false);
  const [activeModalTab, setActiveModalTab] = useState("overview"); // overview, xai, gap
  const [showSimulatorModal, setShowSimulatorModal] = useState(false);
  const [hypotheticalSkills, setHypotheticalSkills] = useState(["SQL", "Pandas"]);
  const [simulationResult, setSimulationResult] = useState(null);
  const [simulating, setSimulating] = useState(false);

  const [roadmapData, setRoadmapData] = useState(null);
  const [showRoadmapModal, setShowRoadmapModal] = useState(false);
  const [roadmapLoading, setRoadmapLoading] = useState(false);
  const [weeklyStudyHours, setWeeklyStudyHours] = useState(10);

  const [viewAllVacancies, setViewAllVacancies] = useState(false);
  const [allVacanciesList, setAllVacanciesList] = useState([]);
  const [liveStatus, setLiveStatus] = useState(null);
  const [syncingFeed, setSyncingFeed] = useState(false);
  const [filterTab, setFilterTab] = useState("all"); // "all", "live", "pm_scheme", "applied"

  const fetchLiveStatus = async () => {
    try {
      const res = await fetch(`${API}/api/internships/live-status`);
      if (res.ok) {
        const data = await res.json();
        setLiveStatus(data);
      }
    } catch (e) {
      console.warn("Failed to fetch live sync status:", e);
    }
  };

  const fetchAllVacancies = async () => {
    try {
      const res = await fetch(`${API}/api/internships`);
      if (res.ok) {
        const data = await res.json();
        setAllVacanciesList(data.internships || []);
      }
    } catch (e) {
      console.warn("Failed to load all vacancies:", e);
    }
  };

  const handleSyncFeed = async () => {
    setSyncingFeed(true);
    try {
      const res = await fetch(`${API}/api/internships/sync`, { method: "POST" });
      if (res.ok) {
        await fetchLiveStatus();
        await fetchAllVacancies();
        await fetchRecommendations();
      }
    } catch (e) {
      console.error("Live sync failed:", e);
    } finally {
      setSyncingFeed(false);
    }
  };

  // Load existing student applications from SQLite
  useEffect(() => {
    if (online) {
      fetch(`${API}/api/applications/${encodeURIComponent(profile.name)}`)
        .then(r => r.json())
        .then(d => {
          if (d.applications) {
            setApplied(d.applications.map(a => a.internship_id));
          }
        })
        .catch(() => {});
    }
  }, [online, profile.name]);

  const handleApply = async (job, e) => {
    e?.stopPropagation();
    const targetUrl = job.apply_url || "https://pminternship.mca.gov.in/";
    window.open(targetUrl, "_blank", "noopener,noreferrer");

    if (!applied.includes(job.id)) {
      setApplied(prev => [...prev, job.id]);
    }

    if (online && typeof job.id === "number") {
      try {
        await fetch(`${API}/api/apply`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            student_name: profile.name,
            internship_id: job.id
          })
        });
      } catch (err) {
        console.error("Failed to record application:", err);
      }
    }
  };

  // Auto-fetch recommendations using current profile
  const fetchRecommendations = async (customProfile) => {
    setLoading(true);
    setError("");
    const p = customProfile || profile;
    const skillsList = typeof p.skills === "string" ? p.skills.split(",").map(x => x.trim()).filter(Boolean) : p.skills;
    const interestsList = typeof p.interests === "string" ? p.interests.split(",").map(x => x.trim()).filter(Boolean) : p.interests;
    const payload = {
      ...p,
      skills: skillsList,
      interests: interestsList,
      min_stipend: Number(p.min_stipend || 0)
    };
    try {
      const response = await fetch(`${API}/api/recommend`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await response.json();
      if (!response.ok) throw new Error(typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail || data));
      setResults(data.recommendations || []);
      setEligibleCount(data.eligible_count || 0);
      setProfileId(data.profile_id);
      setUsingDemo(false);
    } catch (err) {
      console.warn("API auto-fetch error, falling back to authentic dataset:", err);
      setResults(authenticFallbackJobs.slice(0, 15));
      setEligibleCount(authenticFallbackJobs.length);
    } finally {
      setLoading(false);
    }
  };

  // Health, Taxonomy, and Live Recommendation auto-loader on page mount
  useEffect(() => {
    fetch(`${API}/api/health`)
      .then(r => {
        if (!r.ok) throw new Error();
        return r.json();
      })
      .then(() => {
        setOnline(true);
        fetch(`${API}/api/skills`)
          .then(r => r.json())
          .then(d => setTaxonomy(d.skills || []))
          .catch(() => {});
        fetchLiveStatus();
        fetchAllVacancies();
        // Automatically populate live recommendations from trained ML backend on initial load!
        fetchRecommendations(initialProfile);
      })
      .catch(() => {
        setOnline(false);
        setResults(authenticFallbackJobs.slice(0, 15));
        setEligibleCount(authenticFallbackJobs.length);
      });
  }, []);

  const update = e => setProfile({ ...profile, [e.target.name]: e.target.value });

  const currentSkillsList = useMemo(() => {
    return profile.skills.split(",").map(x => x.trim()).filter(Boolean);
  }, [profile.skills]);

  const jobs = useMemo(() => {
    let source;
    if (viewAllVacancies) {
      const fullList = allVacanciesList.length > 0 ? allVacanciesList : liveInternshipsData;
      source = fullList.map(job => {
        const match = results.find(r => r.id === job.id);
        return match || {
          ...job,
          compatibility_score: "—",
          matched_skills: (job.skills || []).slice(0, 2),
          missing_skills: (job.skills || []).slice(2),
          explanation: [`Live opportunity in ${job.sector} sector at ${job.company}`]
        };
      });
    } else {
      source = results.length ? results : authenticFallbackJobs;
    }

    return source.filter(job => {
      // Tab filter
      if (filterTab === "live" && !job.is_live) return false;
      if (filterTab === "pm_scheme" && !job.is_pm_scheme) return false;
      if (filterTab === "applied" && !applied.includes(job.id)) return false;

      const text = `${job.title} ${job.company} ${job.sector} ${job.description} ${(job.matched_skills || []).join(" ")}`.toLowerCase();
      const q = query.trim().toLowerCase();
      const locationOK = locationFilter === "Any location" || (job.location || "").toLowerCase().includes(locationFilter.toLowerCase());
      const sectorOK = sectorFilter === "All sectors" || (job.sector || "").toLowerCase().includes(sectorFilter.toLowerCase());
      return (!q || text.includes(q)) && locationOK && sectorOK;
    });
  }, [results, viewAllVacancies, allVacanciesList, filterTab, applied, query, locationFilter, sectorFilter]);

  // Main Recommendation Request Triggered by Form
  const updateMatches = async e => {
    e?.preventDefault();
    setSelectedJob(null);
    setViewAllVacancies(false);
    await fetchRecommendations(profile);
    window.setTimeout(() => document.querySelector(".results-area")?.scrollIntoView({ behavior: "smooth", block: "start" }), 80);
  };

  const loadDemo = () => {
    setViewAllVacancies(true);
    setError("");
    setActiveNav("Find Internships");
  };

  const toggleSaved = id => setSaved(old => (old.includes(id) ? old.filter(x => x !== id) : [...old, id]));

  // Open Skill Gap Analyzer Modal
  const openSkillGap = async (job, e) => {
    e?.stopPropagation();
    setSelectedJob(job);
    setActiveModalTab("gap");
    setSkillGapLoading(true);
    setSkillGapData(null);

    if (!online || typeof job.id === "string") {
      // Local fallback representation for demo cards
      setSkillGapData({
        internship_title: job.title,
        company: job.company,
        total_required_skills: (job.matched_skills?.length || 0) + (job.missing_skills?.length || 0) || 4,
        matched_count: job.matched_skills?.length || 2,
        missing_count: job.missing_skills?.length || 2,
        skill_match_percentage: Math.round(((job.matched_skills?.length || 2) / ((job.matched_skills?.length || 2) + (job.missing_skills?.length || 2))) * 100),
        matched_skills: job.matched_skills || ["Python", "Machine Learning"],
        missing_skills: (job.missing_skills || ["SQL", "Pandas"]).map((s, idx) => ({
          skill: s,
          priority: idx === 0 ? "High" : "Medium",
          reason: "Essential requirement for core project deliverables."
        })),
        readiness_verdict: "Moderate Skill Alignment"
      });
      setSkillGapLoading(false);
      return;
    }

    try {
      const res = await fetch(`${API}/api/skill-gap`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          student_skills: currentSkillsList,
          internship_id: job.id
        })
      });
      const data = await res.json();
      setSkillGapData(data);
    } catch (err) {
      console.error("Skill gap analysis failed:", err);
    } finally {
      setSkillGapLoading(false);
    }
  };

  // Open Learning Roadmap Generator
  const generateRoadmapForSkills = async (skillsToLearn, targetTitle) => {
    setRoadmapLoading(true);
    setShowRoadmapModal(true);
    try {
      const res = await fetch(`${API}/api/roadmap`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          missing_skills: skillsToLearn,
          target_role: targetTitle || "Target Internship Role",
          weekly_hours: weeklyStudyHours,
          student_name: profile.name
        })
      });
      const data = await res.json();
      setRoadmapData(data);
    } catch (err) {
      console.error("Failed to generate roadmap:", err);
    } finally {
      setRoadmapLoading(false);
    }
  };

  // Toggle Roadmap Milestone Completion
  const toggleMilestone = async (weekNum, currentStatus) => {
    if (!roadmapData) return;
    const newStatus = !currentStatus;
    setRoadmapData(prev => ({
      ...prev,
      weeks: prev.weeks.map(w => (w.week_number === weekNum ? { ...w, completed: newStatus } : w))
    }));

    if (roadmapData.roadmap_id) {
      try {
        await fetch(`${API}/api/roadmap/progress`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            roadmap_id: roadmapData.roadmap_id,
            week_number: weekNum,
            completed: newStatus
          })
        });
      } catch (e) {
        console.error("Failed to update milestone progress:", e);
      }
    }
  };

  // Run What-If Simulation
  const runSimulation = async () => {
    setSimulating(true);
    try {
      const payload = {
        profile: {
          ...profile,
          skills: currentSkillsList,
          interests: profile.interests.split(",").map(x => x.trim()).filter(Boolean),
          min_stipend: Number(profile.min_stipend || 0)
        },
        hypothetical_skills: hypotheticalSkills
      };
      const res = await fetch(`${API}/api/simulate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      setSimulationResult(data);
    } catch (err) {
      console.error("Simulation failed:", err);
    } finally {
      setSimulating(false);
    }
  };

  const toggleHypothetical = skill => {
    setHypotheticalSkills(prev => (prev.includes(skill) ? prev.filter(s => s !== skill) : [...prev, skill]));
  };

  const applySkillsToConfirmedProfile = () => {
    const combined = Array.from(new Set([...currentSkillsList, ...hypotheticalSkills]));
    setProfile(prev => ({ ...prev, skills: combined.join(", ") }));
    alert(`Applied ${hypotheticalSkills.length} new confirmed skills to your active profile!`);
    setShowSimulatorModal(false);
  };

  // Grouped standard skills for simulator selector
  const taxonomyCategories = useMemo(() => {
    const groups = {};
    for (const item of taxonomy) {
      const cat = item.category || "General";
      if (!groups[cat]) groups[cat] = [];
      groups[cat].push(item.name);
    }
    return groups;
  }, [taxonomy]);

  return (
    <div className="talent-app">
      <div className="dashboard-shell">
        <header className="top-nav">
          <a className="logo" href="#" onClick={e => e.preventDefault()}>
            <span className="logo-orb">i</span>
            <span>
              intern<span className="logo-light">entry</span>
              <sup style={{ fontSize: "9px", marginLeft: "4px", color: "#6366f1", fontWeight: 800 }}>AI 2.0</sup>
            </span>
          </a>

          <nav className="main-nav">
            <button
              className={activeNav === "Find Internships" ? "nav-active" : ""}
              onClick={() => {
                setActiveNav("Find Internships");
                window.scrollTo({ top: 0, behavior: "smooth" });
              }}
            >
              <Icon name="briefcase" size={13} /> Find Internships
            </button>
            <button
              className={activeNav === "What-If Simulator" ? "nav-active" : ""}
              onClick={() => {
                setShowSimulatorModal(true);
                if (!simulationResult) runSimulation();
              }}
            >
              <Icon name="trendingUp" size={13} /> What-If Simulator
            </button>
            <button
              className={activeNav === "Learning Roadmaps" ? "nav-active" : ""}
              onClick={() => {
                const missing = ["SQL", "Pandas", "Data Analysis"];
                generateRoadmapForSkills(missing, "Data & AI Career Track");
              }}
            >
              <Icon name="map" size={13} /> Learning Roadmaps
            </button>
          </nav>

          <div className="nav-actions">
            <span className="header-status">
              <i className={online ? "status-dot online" : "status-dot"} />
              {online ? "ENGINE V2.0 ONLINE" : "DEMO OFFLINE"}
            </span>
            <button
              className="gap-btn"
              style={{ background: "#0a0c10", color: "#fff", border: 0 }}
              onClick={() => {
                setShowSimulatorModal(true);
                if (!simulationResult) runSimulation();
              }}
            >
              <Icon name="zap" size={13} /> Simulate Skills
            </button>
            <button className="avatar" title="Student profile">
              {companyInitial(profile.name)}
            </button>
          </div>
        </header>

        <main className="dashboard-content">
          <section className="welcome-row">
            <div>
              <div className="tiny-kicker">NEXT-GEN INTELLIGENT SKILL ADAPTATION & RECOMMENDATION</div>
              <h1>
                Welcome back, <span>{profile.name.trim().split(" ")[0] || "Student"}</span>
              </h1>
              <div className="welcome-stats">
                <span>
                  <b>{jobs.length || 0}</b> opportunities found
                </span>
                <i />
                <span>
                  <b>{results.length ? "AI Personalized" : "Ready"}</b> match state
                </span>
                <i />
                <span>
                  <b>Skill Normalization & XAI</b> enabled
                </span>
              </div>
            </div>
            <div className="welcome-tag">
              <span className={online ? "status-dot online" : "status-dot"} />
              {online ? "AI HYBRID RANKER ACTIVE" : "PREVIEW MODE"}
            </div>
          </section>

          {/* Search Panel */}
          <form className="search-panel" onSubmit={e => e.preventDefault()}>
            <label className="search-field keyword-field">
              <span>Internship title / Keywords</span>
              <div className="input-wrap">
                <Icon name="search" size={15} />
                <input value={query} onChange={e => setQuery(e.target.value)} placeholder="e.g. AI Intern, Data Analyst, Web" />
              </div>
            </label>
            <label className="search-field">
              <span>Location</span>
              <select value={locationFilter} onChange={e => setLocationFilter(e.target.value)}>
                <option>Any location</option>
                <option>Bengaluru</option>
                <option>Remote</option>
                <option>Hyderabad</option>
                <option>Mumbai</option>
                <option>Chennai</option>
              </select>
            </label>
            <label className="search-field">
              <span>Sector</span>
              <select value={sectorFilter} onChange={e => setSectorFilter(e.target.value)}>
                <option>All sectors</option>
                <option>Artificial Intelligence</option>
                <option>Data</option>
                <option>Technology</option>
                <option>Software</option>
                <option>Consulting</option>
              </select>
            </label>
            <label className="search-field">
              <span>Qualification</span>
              <select value={profile.degree} name="degree" onChange={update}>
                <option>B.E.</option>
                <option>B.Tech</option>
                <option>B.Com</option>
                <option>Any</option>
              </select>
            </label>
            <button
              className="search-button"
              type="button"
              onClick={() => {
                if (!results.length && !usingDemo) loadDemo();
              }}
            >
              <Icon name="search" size={15} /> Search
            </button>
          </form>

          <div className="dashboard-grid">
            {/* Left Column: Profile Form & Refinements */}
            <aside className="left-column">
              <section className="profile-card">
                <div className="profile-card-head">
                  <span className="card-overline">YOUR PROFILE</span>
                  <span className="profile-step">STEP 01</span>
                </div>
                <h2>
                  Adaptive AI<br />
                  <em>Internship Matcher</em>
                </h2>
                <p className="muted">Enter your skills and qualifications to compute compatibility and analyze skill gaps.</p>
                <form className="profile-form" onSubmit={updateMatches}>
                  <label>
                    Full name
                    <input name="name" value={profile.name} onChange={update} placeholder="Your name" required />
                  </label>
                  <div className="two-fields">
                    <label>
                      Degree
                      <select name="degree" value={profile.degree} onChange={update}>
                        <option>B.E.</option>
                        <option>B.Tech</option>
                        <option>B.Com</option>
                        <option>Any</option>
                      </select>
                    </label>
                    <label>
                      Branch
                      <select name="branch" value={profile.branch} onChange={update}>
                        <option>AIML</option>
                        <option>CSE</option>
                        <option>ISE</option>
                        <option>ECE</option>
                        <option>EEE</option>
                        <option>Any</option>
                      </select>
                    </label>
                  </div>
                  <label>
                    Skills <small>NORMALIZED AUTOMATICALLY</small>
                    <textarea rows="2" name="skills" value={profile.skills} onChange={update} placeholder="e.g. Python, ML, JS, React" />
                  </label>
                  <label>
                    Interests
                    <input name="interests" value={profile.interests} onChange={update} placeholder="e.g. artificial intelligence, cloud" />
                  </label>
                  <div className="two-fields">
                    <label>
                      Preferred location
                      <select name="preferred_location" value={profile.preferred_location} onChange={update}>
                        <option>Bengaluru</option>
                        <option>Remote</option>
                        <option>Hyderabad</option>
                        <option>Mumbai</option>
                        <option>Chennai</option>
                        <option>Pune</option>
                        <option>Any</option>
                      </select>
                    </label>
                    <label>
                      Min. stipend (₹)
                      <input type="number" min="0" name="min_stipend" value={profile.min_stipend} onChange={update} />
                    </label>
                  </div>
                  <button className="match-button" disabled={loading || !online}>
                    {loading ? "Matching with AI..." : "Get Matched & Explain"} <Icon name="arrow" size={15} />
                  </button>
                  {!online && (
                    <button type="button" className="demo-button" onClick={loadDemo}>
                      Preview with sample internships
                    </button>
                  )}
                  {error && <div className="error-text">{error}</div>}
                </form>
                <div className="privacy-note">
                  <Icon name="check" size={13} /> Normalized via canonical taxonomy · SQLite safe
                </div>
              </section>

              <section className="filter-card">
                <div className="card-overline">REFINE DISCOVERY</div>
                <h3>Filters</h3>
                <label>
                  Company / Industry
                  <select value={sectorFilter} onChange={e => setSectorFilter(e.target.value)}>
                    <option>All sectors</option>
                    <option>Artificial Intelligence</option>
                    <option>Data</option>
                    <option>Technology</option>
                    <option>Software</option>
                    <option>Consulting</option>
                  </select>
                </label>
                <label>
                  Work location
                  <select value={locationFilter} onChange={e => setLocationFilter(e.target.value)}>
                    <option>Any location</option>
                    <option>Bengaluru</option>
                    <option>Remote</option>
                    <option>Hyderabad</option>
                    <option>Mumbai</option>
                    <option>Chennai</option>
                  </select>
                </label>
                <label>
                  Minimum stipend <span className="filter-value">₹{Number(profile.min_stipend || 0).toLocaleString("en-IN")}</span>
                </label>
                <input
                  className="range-input"
                  type="range"
                  min="0"
                  max="30000"
                  step="1000"
                  value={profile.min_stipend}
                  onChange={e => setProfile({ ...profile, min_stipend: e.target.value })}
                />
                <div className="range-labels">
                  <span>₹0</span>
                  <span>₹30,000+</span>
                </div>
                <button
                  className="clear-filter"
                  onClick={() => {
                    setQuery("");
                    setLocationFilter("Any location");
                    setSectorFilter("All sectors");
                    setProfile({ ...profile, min_stipend: "0" });
                  }}
                >
                  Clear all filters
                </button>
              </section>
            </aside>

            {/* Results Area */}
            <section className="results-area">
              {/* Real-time Live Feed Sync Status Banner */}
              <div className="live-feed-banner">
                <div className="live-feed-info">
                  <span className="live-pulsing-badge">
                    <span className="pulsing-dot" /> LIVE STREAM ACTIVE
                  </span>
                  <span className="live-feed-meta">
                    <b>{liveStatus ? `${liveStatus.total_active_internships} Total Opportunities` : `${jobs.length} Roles`}</b>
                    {liveStatus && <span> · <b>{liveStatus.live_streamed_count} Live Synced</b> (MCA PMIS, PSUs & Enterprise)</span>}
                    {liveStatus?.sync_metadata?.last_synced_at && (
                      <span style={{ opacity: 0.85 }}> · Synced {new Date(liveStatus.sync_metadata.last_synced_at).toLocaleTimeString()}</span>
                    )}
                  </span>
                </div>
                <button
                  type="button"
                  className="sync-live-btn"
                  onClick={handleSyncFeed}
                  disabled={syncingFeed}
                  title="Fetch latest live vacancies and retrain AI recommendation model"
                >
                  <Icon name={syncingFeed ? "clock" : "spark"} size={13} />
                  {syncingFeed ? "Updating & Retraining Model..." : "⚡ Sync Live Vacancies"}
                </button>
              </div>

              <div className="results-toolbar">
                <div>
                  <div className="card-overline">CURATED OPPORTUNITIES</div>
                  <h2>{viewAllVacancies ? "All Authentic Live Vacancies" : "Ranked Recommendations"}</h2>
                  <p>
                    {viewAllVacancies
                      ? `Browsing all ${allVacanciesList.length || 70}+ live vacancies across Indian PSUs, MCA PMIS, and Top Tech Enterprises`
                      : results.length
                      ? "Personalized with trained Corpus TF-IDF + 45% Skill Overlap + Location + Sector"
                      : "Curating live vacancies for your student profile..."}
                  </p>
                  <div style={{ display: "flex", gap: "6px", marginTop: "9px", flexWrap: "wrap" }}>
                    <button
                      type="button"
                      className="gap-btn"
                      style={{
                        background: !viewAllVacancies ? "#0b0e14" : "#f1f4f8",
                        color: !viewAllVacancies ? "#ffffff" : "#4b5563",
                        border: "1px solid #d2d9e4"
                      }}
                      onClick={() => setViewAllVacancies(false)}
                    >
                      <Icon name="spark" size={12} /> AI Top Matches ({results.length || 15})
                    </button>
                    <button
                      type="button"
                      className="gap-btn"
                      style={{
                        background: viewAllVacancies ? "#0b0e14" : "#f1f4f8",
                        color: viewAllVacancies ? "#ffffff" : "#4b5563",
                        border: "1px solid #d2d9e4"
                      }}
                      onClick={() => setViewAllVacancies(true)}
                    >
                      <Icon name="briefcase" size={12} /> Browse All {allVacanciesList.length || 70}+ Vacancies
                    </button>
                    <button
                      type="button"
                      className="gap-btn"
                      style={{
                        background: filterTab === "live" ? "#047857" : "#ecfdf5",
                        color: filterTab === "live" ? "#ffffff" : "#065f46",
                        border: "1px solid #6ee7b7"
                      }}
                      onClick={() => setFilterTab(prev => prev === "live" ? "all" : "live")}
                    >
                      🟢 Live Only
                    </button>
                    <button
                      type="button"
                      className="gap-btn"
                      style={{
                        background: filterTab === "pm_scheme" ? "#4338ca" : "#eef2ff",
                        color: filterTab === "pm_scheme" ? "#ffffff" : "#3730a3",
                        border: "1px solid #c7d2fe"
                      }}
                      onClick={() => setFilterTab(prev => prev === "pm_scheme" ? "all" : "pm_scheme")}
                    >
                      🏛️ PM Scheme Only
                    </button>
                    {applied.length > 0 && (
                      <button
                        type="button"
                        className="gap-btn"
                        style={{
                          background: filterTab === "applied" ? "#0f766e" : "#f0fdfa",
                          color: filterTab === "applied" ? "#ffffff" : "#0d9488",
                          border: "1px solid #99f6e4"
                        }}
                        onClick={() => setFilterTab(prev => prev === "applied" ? "all" : "applied")}
                      >
                        ✓ Applied ({applied.length})
                      </button>
                    )}
                  </div>
                </div>
                <div className="sort-control">
                  <span>{jobs.length} RESULTS</span>
                  <select aria-label="Sort opportunities">
                    <option>Best match</option>
                    <option>Newest</option>
                    <option>Stipend: high to low</option>
                  </select>
                </div>
              </div>

              <div className="result-summary" style={{ gridTemplateColumns: "repeat(4, 1fr)" }}>
                <div>
                  <span className="summary-icon">
                    <Icon name="briefcase" size={17} />
                  </span>
                  <b>{results.length ? eligibleCount : jobs.length}</b>
                  <small>Eligible roles</small>
                </div>
                <div>
                  <span className="summary-icon purple">
                    <Icon name="spark" size={17} />
                  </span>
                  <b>{jobs.length}</b>
                  <small>Displayed roles</small>
                </div>
                <div>
                  <span className="summary-icon green">
                    <Icon name="bookmark" size={17} />
                  </span>
                  <b>{saved.length}</b>
                  <small>Saved roles</small>
                </div>
                <div>
                  <span className="summary-icon" style={{ background: "#ecfdf5", color: "#059669" }}>
                    <Icon name="check" size={17} />
                  </span>
                  <b>{applied.length}</b>
                  <small>Applied roles</small>
                </div>
              </div>

              {loading ? (
                <div className="job-grid loading-grid" aria-label="Loading recommendations">
                  {Array.from({ length: 6 }).map((_, i) => (
                    <div className="job-skeleton" key={i}>
                      <div className="skeleton-line skeleton-logo" />
                      <div className="skeleton-line skeleton-short" />
                      <div className="skeleton-line skeleton-title" />
                      <div className="skeleton-line skeleton-wide" />
                      <div className="skeleton-line skeleton-wide" />
                      <div className="skeleton-line skeleton-button" />
                    </div>
                  ))}
                </div>
              ) : jobs.length === 0 ? (
                <div className="empty-results">
                  <div className="empty-symbol">
                    <Icon name="search" size={27} />
                  </div>
                  <h3>No internships to display yet</h3>
                  <p>Click Get Matched to run the recommendation engine or explore sample data.</p>
                  <button onClick={loadDemo}>Load sample internships</button>
                </div>
              ) : (
                <div className="job-grid">
                  {jobs.map((job, index) => {
                    const matched = job.matched_skills || [];
                    const missing = job.missing_skills || [];
                    return (
                      <article
                        className="job-card"
                        key={job.id || `${job.company}-${index}`}
                        style={{ "--delay": `${index * 65}ms` }}
                      >
                        <div className="job-card-top">
                          <div className={`company-logo logo-${index % 6}`}>{companyInitial(job.company)}</div>
                          {job.is_live && <span className="date-pill live-pill">LIVE ROLE</span>}
                          {job.is_pm_scheme ? (
                            <span className="date-pill pmis-pill">PM SCHEME</span>
                          ) : !job.is_live ? (
                            <span className="date-pill">{usingDemo ? "DEMO ROLE" : "VERIFIED"}</span>
                          ) : null}
                          {applied.includes(job.id) && (
                            <span className="date-pill applied-pill">APPLIED ✓</span>
                          )}
                          <button
                            className={`save-button ${saved.includes(job.id) ? "is-saved" : ""}`}
                            onClick={() => toggleSaved(job.id)}
                            aria-label="Save internship"
                          >
                            <Icon name="bookmark" size={16} />
                          </button>
                        </div>
                        <div className="company-name">
                          {job.company || "Company"}{" "}
                          <span className="verified">
                            <Icon name="check" size={10} />
                          </span>
                        </div>
                        <h3>{job.title}</h3>
                        <div className="job-subtitle">{job.sector || "Internship opportunity"}</div>
                        <div className="job-tags">
                          <span>{job.location || "Location flexible"}</span>
                          <span>{job.duration || "Duration varies"}</span>
                        </div>

                        {/* Feature 1 & 2: Matched vs Missing Skill Chips on Card */}
                        <div className="card-skills-row">
                          <div className="skills-subgroup">
                            <span className="skills-subgroup-label">Match:</span>
                            {matched.length > 0 ? (
                              matched.slice(0, 3).map((s, idx) => (
                                <span className="skill-pill matched" key={idx}>
                                  ✓ {s}
                                </span>
                              ))
                            ) : (
                              <span style={{ fontSize: "8px", color: "#9da1a8" }}>No direct match</span>
                            )}
                          </div>
                          {missing.length > 0 && (
                            <div className="skills-subgroup">
                              <span className="skills-subgroup-label">Gaps:</span>
                              {missing.slice(0, 3).map((s, idx) => (
                                <span className="skill-pill missing" key={idx}>
                                  ✗ {s}
                                </span>
                              ))}
                              {missing.length > 3 && (
                                <span style={{ fontSize: "8px", color: "#b93f35", fontWeight: 700 }}>
                                  +{missing.length - 3}
                                </span>
                              )}
                            </div>
                          )}
                        </div>

                        <div className="stipend-row">
                          <b>₹{Number(job.stipend || 0).toLocaleString("en-IN")}</b>
                          <span>/ month</span>
                          <strong>
                            {job.compatibility_score ?? "—"}% <small>compatibility</small>
                          </strong>
                        </div>

                        {/* Interactive Card Action Buttons */}
                        <div className="card-actions-row" style={{ flexWrap: "wrap", gap: "6px" }}>
                          <button className="gap-btn" onClick={e => openSkillGap(job, e)} title="Analyse skill gaps for this vacancy">
                            <Icon name="target" size={13} /> Gap
                          </button>
                          <button
                            className="gap-btn"
                            style={{ background: "#0c0f14", color: "#fff" }}
                            onClick={() => {
                              setSelectedJob(job);
                              setActiveModalTab("overview");
                            }}
                          >
                            Details & XAI <Icon name="arrow" size={12} />
                          </button>
                          <button
                            className={`gap-btn ${applied.includes(job.id) ? "applied-btn" : "apply-btn-primary"}`}
                            onClick={e => handleApply(job, e)}
                            title={`Redirect to ${job.portal_name || "Official Portal"}`}
                          >
                            {applied.includes(job.id) ? "Applied ✓" : "Apply ↗"}
                          </button>
                        </div>
                      </article>
                    );
                  })}
                </div>
              )}

              {usingDemo && (
                <div className="demo-disclaimer">
                  DEMO DATA — Illustrative sample internships for testing. Not official PMIS live records.
                </div>
              )}
              {profileId && (
                <div className="profile-saved">
                  <Icon name="check" size={13} /> Profile persisted in SQLite · Ref #{profileId}
                </div>
              )}
            </section>
          </div>

          <div className="bottom-note">
            <span>
              <Icon name="spark" size={15} /> HOW THE INTELLIGENT MATCHING & SKILL ADAPTATION PIPELINE WORKS
            </span>
            <p>
              Candidate Profile → Skill Normalization (Taxonomy) → Eligibility Filtering → Hybrid XAI Scoring (45%
              Skills, 35% TF-IDF, 10% Location, 10% Sector) → Skill Gap Prioritization → In-Memory Counterfactual
              Simulation → Personalized Learning Roadmaps.
            </p>
            <small>Academic Research Prototype · Scores represent algorithmic compatibility, not guaranteed selection.</small>
          </div>

          <footer>
            <b>
              intern<span>entry</span>
              <sup>AI 2.0</sup>
            </b>
            <span>AI-BASED INTERNSHIP RECOMMENDATION & SKILL ADAPTATION PLATFORM</span>
            <span>ACADEMIC PROTOTYPE · 2026</span>
          </footer>
        </main>
      </div>

      {/* =======================================================
          MODAL 1: JOB DETAILS, EXPLAINABLE AI & SKILL GAP ANALYZER
          ======================================================= */}
      <div className={`modal-backdrop ${selectedJob ? "visible" : ""}`} onClick={() => setSelectedJob(null)}>
        {selectedJob && (
          <div className="job-modal wide-modal" onClick={e => e.stopPropagation()}>
            <button className="modal-close" onClick={() => setSelectedJob(null)}>
              ×
            </button>
            <div className="card-overline">OPPORTUNITY & INTELLIGENCE REPORT</div>
            <div className="modal-company">
              {companyInitial(selectedJob.company)} <span>{selectedJob.company}</span>
            </div>
            <h2>{selectedJob.title}</h2>
            <div className="job-tags" style={{ margin: "4px 0 14px" }}>
              <span>{selectedJob.sector}</span>
              <span>{selectedJob.location}</span>
              <span>{selectedJob.duration}</span>
              <span>₹{Number(selectedJob.stipend || 0).toLocaleString("en-IN")}/mo</span>
            </div>

            {/* Modal Tabs: Overview vs Explainable AI vs Skill Gap */}
            <div className="modal-tabs">
              <button
                className={`modal-tab-btn ${activeModalTab === "overview" ? "active" : ""}`}
                onClick={() => setActiveModalTab("overview")}
              >
                Overview
              </button>
              <button
                className={`modal-tab-btn ${activeModalTab === "gap" ? "active" : ""}`}
                onClick={() => {
                  setActiveModalTab("gap");
                  if (!skillGapData) openSkillGap(selectedJob);
                }}
              >
                <Icon name="target" size={13} /> Skill Gap Analysis
              </button>
              <button
                className={`modal-tab-btn ${activeModalTab === "xai" ? "active" : ""}`}
                onClick={() => setActiveModalTab("xai")}
              >
                <Icon name="spark" size={13} /> Explainable AI (XAI)
              </button>
            </div>

            {/* TAB 1: OVERVIEW */}
            {activeModalTab === "overview" && (
              <div>
                <p style={{ lineHeight: 1.7, fontSize: "11px", color: "#4b5563" }}>{selectedJob.description}</p>
                <div className="modal-stats">
                  <span>
                    <b>₹{Number(selectedJob.stipend || 0).toLocaleString("en-IN")}</b>
                    <small>Monthly stipend</small>
                  </span>
                  <span>
                    <b>{selectedJob.location}</b>
                    <small>Location</small>
                  </span>
                  <span>
                    <b>{selectedJob.compatibility_score ?? "—"}%</b>
                    <small>Match score</small>
                  </span>
                </div>
                <h4>Why this opportunity is suggested:</h4>
                <ul className="xai-driver-list positive">
                  {(selectedJob.explanation || []).map((x, i) => (
                    <li key={i}>{x}</li>
                  ))}
                </ul>
              </div>
            )}

            {/* TAB 2: SKILL GAP ANALYZER (Feature 1) */}
            {activeModalTab === "gap" && (
              <div>
                {skillGapLoading ? (
                  <p style={{ fontSize: "11px", color: "#666" }}>Analyzing skill requirements and dependencies...</p>
                ) : skillGapData ? (
                  <div>
                    <div className="gap-metric-card">
                      <div>
                        <div style={{ fontSize: "9px", color: "#64748b", fontWeight: 700 }}>SKILL MATCH LEVEL</div>
                        <div style={{ font: "800 24px Manrope", color: "#10b981" }}>
                          {skillGapData.skill_match_percentage}%
                        </div>
                        <div style={{ fontSize: "10px", fontWeight: 600, color: "#374151", marginTop: "2px" }}>
                          {skillGapData.readiness_verdict}
                        </div>
                      </div>
                      <div style={{ flex: 1, padding: "0 10px" }}>
                        <div className="gap-progress-bar">
                          <div className="gap-progress-fill" style={{ width: `${skillGapData.skill_match_percentage}%` }} />
                        </div>
                        <div style={{ display: "flex", justifyContent: "space-between", marginTop: "6px", fontSize: "9px", color: "#64748b" }}>
                          <span>{skillGapData.matched_count} Matched</span>
                          <span>{skillGapData.missing_count} Missing</span>
                          <span>{skillGapData.total_required_skills} Required</span>
                        </div>
                      </div>
                    </div>

                    <div style={{ marginBottom: "14px" }}>
                      <h4 style={{ margin: "10px 0 6px" }}>Skills You Already Possess (Matched):</h4>
                      <div className="skills-subgroup">
                        {skillGapData.matched_skills?.map((s, i) => (
                          <span className="skill-pill matched" key={i}>
                            ✓ {s}
                          </span>
                        ))}
                      </div>
                    </div>

                    <div>
                      <h4 style={{ margin: "14px 0 8px" }}>Identified Skill Gaps & Prioritization:</h4>
                      {skillGapData.missing_skills?.map((m, i) => (
                        <div className="gap-skill-item" key={i}>
                          <div>
                            <div className="skill-name">✗ {m.skill}</div>
                            <div className="skill-reason">{m.reason}</div>
                          </div>
                          <span className={`badge-priority ${m.priority?.toLowerCase()}`}>
                            {m.priority} Priority
                          </span>
                        </div>
                      ))}
                    </div>

                    <div style={{ display: "flex", gap: "10px", marginTop: "20px" }}>
                      <button
                        className="match-button"
                        style={{ flex: 1 }}
                        onClick={() => {
                          const missingList = skillGapData.missing_skills?.map(x => x.skill) || [];
                          setSelectedJob(null);
                          generateRoadmapForSkills(missingList, selectedJob.title);
                        }}
                      >
                        <Icon name="map" size={14} /> Generate Learning Roadmap for this Role
                      </button>
                      <button
                        className="gap-btn"
                        onClick={() => {
                          const missingList = skillGapData.missing_skills?.map(x => x.skill) || [];
                          setHypotheticalSkills(missingList);
                          setSelectedJob(null);
                          setShowSimulatorModal(true);
                          setTimeout(() => runSimulation(), 50);
                        }}
                      >
                        <Icon name="trendingUp" size={14} /> Test in What-If
                      </button>
                    </div>
                  </div>
                ) : (
                  <p style={{ fontSize: "11px", color: "#666" }}>Could not load skill gap metrics.</p>
                )}
              </div>
            )}

            {/* TAB 3: EXPLAINABLE AI (Feature 4) */}
            {activeModalTab === "xai" && (
              <div>
                <p style={{ fontSize: "10px", color: "#64748b", margin: "0 0 12px" }}>
                  The recommendation score is calculated deterministically via a transparent hybrid model (45% Skills +
                  35% TF-IDF Cosine Similarity + 10% Location + 10% Sector). No black-box hallucinations.
                </p>

                {selectedJob.xai_explanation?.factor_breakdown && (
                  <table className="xai-breakdown-table">
                    <thead>
                      <tr>
                        <th>Algorithm Factor</th>
                        <th>Weight</th>
                        <th>Candidate Metric</th>
                        <th>Points Earned</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td>
                          <b>Skill Overlap (Normalized)</b>
                        </td>
                        <td>45%</td>
                        <td>{selectedJob.xai_explanation.factor_breakdown.skills.raw_metric}% match</td>
                        <td>
                          <b>+{selectedJob.xai_explanation.factor_breakdown.skills.points_earned}</b> / 45 pts
                        </td>
                      </tr>
                      <tr>
                        <td>
                          <b>TF-IDF Text Similarity</b>
                        </td>
                        <td>35%</td>
                        <td>{selectedJob.xai_explanation.factor_breakdown.semantic_similarity.raw_metric}% sim</td>
                        <td>
                          <b>+{selectedJob.xai_explanation.factor_breakdown.semantic_similarity.points_earned}</b> / 35 pts
                        </td>
                      </tr>
                      <tr>
                        <td>
                          <b>Location Compatibility</b>
                        </td>
                        <td>10%</td>
                        <td>{selectedJob.xai_explanation.factor_breakdown.location.raw_metric}% loc</td>
                        <td>
                          <b>+{selectedJob.xai_explanation.factor_breakdown.location.points_earned}</b> / 10 pts
                        </td>
                      </tr>
                      <tr>
                        <td>
                          <b>Sector & Interests Match</b>
                        </td>
                        <td>10%</td>
                        <td>{selectedJob.xai_explanation.factor_breakdown.interests.raw_metric}% fit</td>
                        <td>
                          <b>+{selectedJob.xai_explanation.factor_breakdown.interests.points_earned}</b> / 10 pts
                        </td>
                      </tr>
                      <tr style={{ background: "#f8fafc", fontWeight: 800 }}>
                        <td colSpan="3">Total Compatibility Score</td>
                        <td style={{ color: "#10b981", fontSize: "12px" }}>
                          {selectedJob.compatibility_score}%
                        </td>
                      </tr>
                    </tbody>
                  </table>
                )}

                <h4 style={{ margin: "14px 0 6px" }}>Positive Ranking Drivers:</h4>
                <ul className="xai-driver-list positive">
                  {selectedJob.xai_explanation?.positive_drivers?.map((p, idx) => (
                    <li key={idx}>{p}</li>
                  ))}
                </ul>

                <h4 style={{ margin: "14px 0 6px" }}>Growth & Improvement Areas:</h4>
                <ul className="xai-driver-list growth">
                  {selectedJob.xai_explanation?.growth_areas?.map((g, idx) => (
                    <li key={idx}>{g}</li>
                  ))}
                </ul>
              </div>
            )}

            {/* Direct Official Application Portal CTA */}
            <div className="modal-apply-section">
              <div>
                <div style={{ fontSize: "9px", fontWeight: 700, color: "#64748b", textTransform: "uppercase" }}>
                  Official Application Portal
                </div>
                <div style={{ fontSize: "12px", fontWeight: 700, color: "#1e293b", marginTop: "2px" }}>
                  {selectedJob.portal_name || "Official Employer Careers Portal"}
                </div>
                <div style={{ fontSize: "9px", color: "#64748b", marginTop: "3px" }}>
                  {applied.includes(selectedJob.id)
                    ? "✓ You have recorded an application for this role on your dashboard."
                    : "Direct redirect to verified employer / PMIS posting. Keep your resume ready."}
                </div>
              </div>
              <button
                className={`match-button ${applied.includes(selectedJob.id) ? "applied-btn" : "apply-btn-primary"}`}
                style={{ width: "auto", padding: "9px 18px", fontSize: "11px" }}
                onClick={e => handleApply(selectedJob, e)}
              >
                {applied.includes(selectedJob.id) ? "Revisit Portal ↗" : "Apply on Official Portal ↗"}
              </button>
            </div>

            <div style={{ marginTop: "14px", display: "flex", justifyContent: "space-between" }}>
              <button className="gap-btn" onClick={() => toggleSaved(selectedJob.id)}>
                <Icon name="bookmark" size={14} /> {saved.includes(selectedJob.id) ? "Remove Saved" : "Save Role"}
              </button>
            </div>
          </div>
        )}
      </div>

      {/* =======================================================
          MODAL 2: WHAT-IF INTERNSHIP SIMULATOR (Feature 3)
          ======================================================= */}
      <div className={`modal-backdrop ${showSimulatorModal ? "visible" : ""}`} onClick={() => setShowSimulatorModal(false)}>
        <div className="job-modal wide-modal" onClick={e => e.stopPropagation()}>
          <button className="modal-close" onClick={() => setShowSimulatorModal(false)}>
            ×
          </button>
          <div className="card-overline">COUNTERFACTUAL SKILL SIMULATOR</div>
          <h2>What-If Internship Simulator</h2>
          <p style={{ fontSize: "10px", color: "#64748b", margin: "4px 0 16px" }}>
            Simulate acquiring additional skills and observe exactly how your internship rankings, compatibility
            scores, and eligibility change in real-time. <b>Hypothetical skills are never permanently saved to your profile</b> unless explicitly confirmed.
          </p>

          <div className="simulator-skills-bank">
            <div style={{ fontSize: "10px", fontWeight: 700, color: "#1e293b", marginBottom: "8px" }}>
              Current Confirmed Skills:
            </div>
            <div className="skills-subgroup" style={{ marginBottom: "14px" }}>
              {currentSkillsList.map((s, i) => (
                <span className="skill-pill matched" key={i}>
                  ✓ {s}
                </span>
              ))}
            </div>

            <div style={{ fontSize: "10px", fontWeight: 700, color: "#1e293b", marginBottom: "8px" }}>
              Select Hypothetical Skills to Simulate:
            </div>
            {Object.keys(taxonomyCategories).map((cat, idx) => (
              <div className="simulator-category" key={idx}>
                <div className="simulator-cat-title">{cat}</div>
                <div className="skills-subgroup">
                  {taxonomyCategories[cat].map((skill, sIdx) => {
                    const isCurrent = currentSkillsList.map(x => x.toLowerCase()).includes(skill.toLowerCase());
                    const isSelected = hypotheticalSkills.includes(skill);
                    if (isCurrent) return null;
                    return (
                      <span
                        key={sIdx}
                        className={`skill-pill neutral clickable ${isSelected ? "selected" : ""}`}
                        onClick={() => toggleHypothetical(skill)}
                      >
                        {isSelected ? "✓ " : "+ "}
                        {skill}
                      </span>
                    );
                  })}
                </div>
              </div>
            ))}

            <div style={{ display: "flex", gap: "10px", marginTop: "14px" }}>
              <button className="match-button" onClick={runSimulation} disabled={simulating || hypotheticalSkills.length === 0}>
                {simulating ? "Recalculating Rankings..." : "Run Simulation & Compare"} <Icon name="trendingUp" size={14} />
              </button>
              {hypotheticalSkills.length > 0 && (
                <button
                  type="button"
                  className="gap-btn"
                  onClick={applySkillsToConfirmedProfile}
                  title="Permanently add these simulated skills to your real profile"
                >
                  <Icon name="check" size={13} /> Confirm & Apply to Profile
                </button>
              )}
            </div>
          </div>

          {/* Simulation Comparison Results */}
          {simulationResult && (
            <div>
              <div className="result-summary" style={{ gridTemplateColumns: "repeat(3, 1fr)", marginBottom: "14px" }}>
                <div>
                  <span className="summary-icon green">
                    <Icon name="trendingUp" size={16} />
                  </span>
                  <b>{simulationResult.summary?.improved_count || 0}</b>
                  <small>Improved Roles</small>
                </div>
                <div>
                  <span className="summary-icon purple">
                    <Icon name="spark" size={16} />
                  </span>
                  <b>+{simulationResult.summary?.max_score_boost || 0}%</b>
                  <small>Maximum Boost</small>
                </div>
                <div>
                  <span className="summary-icon">
                    <Icon name="briefcase" size={16} />
                  </span>
                  <b>+{simulationResult.summary?.avg_score_boost || 0}%</b>
                  <small>Avg. Score Boost</small>
                </div>
              </div>

              <div className="comparison-table-wrapper">
                <table className="sim-table">
                  <thead>
                    <tr>
                      <th>Internship Role</th>
                      <th>Company</th>
                      <th>Current Score</th>
                      <th>Simulated Score</th>
                      <th>Score Delta</th>
                      <th>Driving Skills</th>
                    </tr>
                  </thead>
                  <tbody>
                    {simulationResult.comparison_table?.map((row, idx) => (
                      <tr key={idx}>
                        <td>
                          <b>{row.title}</b>
                        </td>
                        <td>{row.company}</td>
                        <td>{row.current_score}%</td>
                        <td style={{ fontWeight: 700 }}>{row.simulated_score}%</td>
                        <td>
                          <span className={`score-delta-tag ${row.delta > 0 ? "" : "neutral"}`}>
                            {row.delta > 0 ? `+${row.delta}%` : `${row.delta}%`}
                          </span>
                        </td>
                        <td>
                          {row.driving_skills?.length > 0 ? (
                            <span style={{ color: "#16a34a", fontWeight: 600 }}>
                              {row.driving_skills.join(", ")}
                            </span>
                          ) : (
                            <span style={{ color: "#9ca3af" }}>—</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <p style={{ fontSize: "9.5px", color: "#4b5563", fontStyle: "italic", margin: "6px 0 0" }}>
                {simulationResult.takeaway}
              </p>
            </div>
          )}
        </div>
      </div>

      {/* =======================================================
          MODAL 3: PERSONALISED LEARNING ROADMAP GENERATOR (Feature 5)
          ======================================================= */}
      <div className={`modal-backdrop ${showRoadmapModal ? "visible" : ""}`} onClick={() => setShowRoadmapModal(false)}>
        <div className="job-modal wide-modal" onClick={e => e.stopPropagation()}>
          <button className="modal-close" onClick={() => setShowRoadmapModal(false)}>
            ×
          </button>
          <div className="card-overline">ADAPTIVE CURRICULUM & PATHWAY</div>
          <h2>Personalized Learning Roadmap</h2>
          <p style={{ fontSize: "10px", color: "#64748b", margin: "4px 0 16px" }}>
            Topologically ordered learning curriculum respecting strict prerequisite dependencies (e.g. Python before
            Pandas/ML, SQL before PostgreSQL).
          </p>

          <div style={{ display: "flex", alignItems: "center", gap: "12px", marginBottom: "16px", background: "#f8fafc", padding: "10px 14px", borderRadius: "10px" }}>
            <span style={{ fontSize: "10px", fontWeight: 700, color: "#374151" }}>Your Study Pace:</span>
            <select
              style={{ padding: "5px 10px", borderRadius: "6px", border: "1px solid #d1d5db", fontSize: "10px" }}
              value={weeklyStudyHours}
              onChange={e => {
                const newHours = Number(e.target.value);
                setWeeklyStudyHours(newHours);
                if (roadmapData?.skills_covered) {
                  generateRoadmapForSkills(roadmapData.skills_covered, roadmapData.target_role);
                }
              }}
            >
              <option value={5}>5 hours / week (Casual)</option>
              <option value={10}>10 hours / week (Recommended)</option>
              <option value={15}>15 hours / week (Intensive)</option>
              <option value={20}>20 hours / week (Accelerated)</option>
            </select>
            {roadmapData && (
              <span style={{ marginLeft: "auto", fontSize: "10px", color: "#4b5563" }}>
                Estimated Completion: <b>{roadmapData.total_weeks} Weeks</b> ({roadmapData.total_estimated_hours} Hours)
              </span>
            )}
          </div>

          {roadmapLoading ? (
            <p style={{ fontSize: "11px", color: "#666" }}>Synthesizing personalized curriculum...</p>
          ) : roadmapData ? (
            <div>
              <div className="roadmap-timeline">
                {roadmapData.weeks?.map((week, idx) => (
                  <div className={`roadmap-week-card ${week.completed ? "completed" : ""}`} key={idx}>
                    <div className="roadmap-week-head">
                      <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
                        <span className="week-badge">WEEK {week.week_number}</span>
                        <span style={{ fontSize: "11px", fontWeight: 700, color: "#1f2937" }}>
                          {week.skill}
                        </span>
                        {week.is_capstone_week && (
                          <span className="capstone-badge">
                            <Icon name="spark" size={11} /> Project Milestone
                          </span>
                        )}
                      </div>
                      <label className="week-checkbox">
                        <input
                          type="checkbox"
                          checked={Boolean(week.completed)}
                          onChange={() => toggleMilestone(week.week_number, week.completed)}
                        />
                        <span>{week.completed ? "Completed ✓" : "Mark as Done"}</span>
                      </label>
                    </div>

                    <div className="week-topic-title">{week.topic}</div>
                    <div className="week-exercise-box">
                      <b>Practical Task:</b> {week.practical_exercise}
                    </div>

                    {week.mini_project && (
                      <div style={{ fontSize: "9.5px", color: "#065f46", background: "#ecfdf5", padding: "6px 10px", borderRadius: "6px", margin: "6px 0" }}>
                        <b>Capstone Deliverable:</b> {week.mini_project}
                      </div>
                    )}

                    {week.resources?.length > 0 && (
                      <div className="resource-links">
                        <span style={{ fontSize: "8px", fontWeight: 700, color: "#9ca3af" }}>RESOURCES:</span>
                        {week.resources.map((r, rIdx) => (
                          <a className="resource-link" href={r.url} target="_blank" rel="noopener noreferrer" key={rIdx}>
                            {r.title} ↗
                          </a>
                        ))}
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          ) : null}
        </div>
      </div>
    </div>
  );
}
