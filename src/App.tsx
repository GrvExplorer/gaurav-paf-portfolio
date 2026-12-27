import React, { useEffect, useMemo, useRef, useState } from 'react';
import profileData from './data/profile.json';
import postsData from './data/instagram-posts.json';
import type { InstagramDataset, InstagramPost } from './types';

type FilterKey = 'all' | 'truthwarrior999' | 'solvermindset' | 'reels' | 'posters';

interface PipelineStage {
  id: string;
  number: string;
  title: string;
  shortTitle: string;
  summary: string;
  details: string[];
  tools: string[];
  checkLabel: string;
  checkValue: string;
}

const PIPELINE_STAGES: PipelineStage[] = [
  {
    id: 'observation',
    number: '01',
    title: 'Observation & Trend Mining',
    shortTitle: 'Observation',
    summary:
      'Every piece begins with real human friction — the recurring “just let this exam, promotion, or weekend pass” loop — paired with daily study of short-form retention patterns.',
    details: [
      'Track what young audiences actually pause for across Instagram Reels, Shorts, and Gita community discussions without chasing shallow viral gimmicks.',
      'Separate genuine psychological blind spots (fear, borrowed motivation, postponed living) from noisy internet outrage.',
      'Pair one sharp everyday question with an exact Acharya Prashant clip or Advaita Vedanta contrast before opening any editor.',
    ],
    tools: ['Instagram Insights', 'Audience Comment Mining', 'Gita Session Notes'],
    checkLabel: 'Filter Question',
    checkValue: 'Does this interrupt conditioning — or merely entertain it?',
  },
  {
    id: 'ideation',
    number: '02',
    title: 'AI Ideation & Script Tightening',
    shortTitle: 'AI Ideation',
    summary:
      'Use Claude, ChatGPT, Grok, and Gemini as structured sparring partners to stress-test 3-second opening hooks, tighten Hindi/English phrasing, and strip out filler.',
    details: [
      'Draft 5–8 hook variations and ruthlessly cut any line that sounds like motivational fluff or clickbait exaggeration.',
      'Check Hindi and English subtitle phrasing side-by-side so philosophical precision stays intact when read on a muted phone screen.',
      'Map visual beats to exact timestamps so the first 3 seconds establish tension and clarity immediately.',
    ],
    tools: ['Claude', 'ChatGPT', 'Grok', 'Gemini'],
    checkLabel: 'Tone Audit',
    checkValue: 'Clarity over comfort. Mirror over motivation. Zero distortion of the teaching.',
  },
  {
    id: 'craft',
    number: '03',
    title: 'Video Editing & Poster Craft',
    shortTitle: 'Edit & Design',
    summary:
      'Assemble tight retention cuts, custom AI opening visuals, clean Devanagari/Latin typography, and balanced voice-first audio using modern editing and programmatic pipelines.',
    details: [
      'Cut dead breaths and pacing drags cleanly while preserving the natural weight and silence of Acharya Prashant’s voice.',
      'Generate crisp, style-consistent visual frames and editorial posters using AI image pipelines (Nano Banana 3) and disciplined grid typography.',
      'Use FFmpeg and code-assisted motion graphics for repeatable subtitle timing, aspect-ratio precision (9:16 & 4:5), and clean exports.',
    ],
    tools: ['Nano Banana 3', 'FFmpeg', 'Code-Assisted Motion', 'Editorial Typography'],
    checkLabel: 'Visual Standard',
    checkValue: 'No visual clutter, no cropped headlines, readable at arm’s length on a 390px screen.',
  },
  {
    id: 'qa',
    number: '04',
    title: 'Quality Check & On-Time Delivery',
    shortTitle: 'QA & Delivery',
    summary:
      'Review every frame on mobile before publishing — verifying legibility, audio loudness, philosophical faithfulness, and punctual delivery.',
    details: [
      'Verify safe-zone margins so Instagram’s UI buttons and caption overlay never obscure subtitles or poster focal points.',
      'Normalize voice clarity against subtle background beds so speech remains effortless to hear on phone speakers.',
      'Batch assets cleanly with organized source files so revisions requested by Foundation editors can be turned around quickly.',
    ],
    tools: ['Mobile Safe-Zone Check', 'Loudness Normalization', 'Structured Asset Archive'],
    checkLabel: 'Delivery Discipline',
    checkValue: 'Ready before deadline, open to direct editorial critique, zero excuses.',
  },
];

const ROLE_PROOF_CARDS = [
  {
    index: 'I',
    requirement: 'AI-Powered Content Production (Video & Posters)',
    headline: 'Human editorial judgment, accelerated by AI craft.',
    body: 'Running @truthwarrior999 and @solvermindset requires turning raw talks and sharp ideas into finished 9:16 reels and 4:5 posters consistently. I pair Claude, ChatGPT, Grok, Gemini, Nano Banana 3, FFmpeg, and code-assisted motion workflows to move from concept to polished visual faster — without letting the output look synthetic or hollow.',
    proof: 'Verified snapshot on @solvermindset: 2.5L views across 10 posts in 30 days (including DISRUPTION at 63.8K and MOTIVATION at 27.1K).',
  },
  {
    index: 'II',
    requirement: 'Trend Research & Concept Reframing',
    headline: 'Trend-to-Truth Research System — never mindless trend-chasing.',
    body: 'Most social media accounts copy a viral format and lose their message. My research workflow studies why a hook holds attention in the first three seconds, identifies the everyday restlessness behind a cultural trend, and reframes it into an honest self-inquiry prompt aligned with Acharya Prashant’s teachings.',
    proof: 'Focuses on scroll-stopping mirror questions around fear, borrowed motivation, postponed living, and hidden emotional costs.',
  },
  {
    index: 'III',
    requirement: 'Deadline Discipline & Consistent Quality',
    headline: 'Repeatable cadence, clean files, and zero ego in revisions.',
    body: 'Managing two active Instagram pages alongside B.Com studies and Gita sessions demanded a repeatable batch pipeline — scripted hooks, reusable typography systems, and strict pre-publish checklists. I treat deadlines as non-negotiable and welcome direct editorial feedback to raise the bar every cycle.',
    proof: 'Structured data-driven workflow, mobile readability checks on every cut, and full availability for all 7 days of the Bootcamp.',
  },
];

const dataset = postsData as InstagramDataset;

export default function App() {
  const [activeFilter, setActiveFilter] = useState<FilterKey>('all');
  const [activePipelineIdx, setActivePipelineIdx] = useState<number>(0);
  const [selectedPostId, setSelectedPostId] = useState<string | null>(null);
  const [mobileMenuOpen, setMobileMenuOpen] = useState<boolean>(false);
  const [scrollProgress, setScrollProgress] = useState<number>(0);
  const lastTriggerRef = useRef<HTMLElement | null>(null);

  const featuredPost = useMemo(
    () => dataset.posts.find((p) => p.featured) || dataset.posts[0],
    []
  );

  const filteredPosts = useMemo(() => {
    switch (activeFilter) {
      case 'truthwarrior999':
        return dataset.posts.filter((p) => p.handle === 'truthwarrior999');
      case 'solvermindset':
        return dataset.posts.filter((p) => p.handle === 'solvermindset');
      case 'reels':
        return dataset.posts.filter((p) => p.mediaType === 'reel');
      case 'posters':
        return dataset.posts.filter((p) => p.mediaType === 'poster' || p.mediaType === 'carousel');
      default:
        return dataset.posts;
    }
  }, [activeFilter]);

  const selectedIndex = useMemo(
    () => (selectedPostId ? filteredPosts.findIndex((p) => p.id === selectedPostId) : -1),
    [filteredPosts, selectedPostId]
  );

  const selectedPost: InstagramPost | null = useMemo(() => {
    if (!selectedPostId) return null;
    if (selectedIndex >= 0) return filteredPosts[selectedIndex];
    return dataset.posts.find((p) => p.id === selectedPostId) || null;
  }, [filteredPosts, selectedIndex, selectedPostId]);

  const openModal = (post: InstagramPost, triggerEl?: HTMLElement | null) => {
    if (triggerEl) lastTriggerRef.current = triggerEl;
    setSelectedPostId(post.id);
  };

  const closeModal = () => {
    setSelectedPostId(null);
    setTimeout(() => lastTriggerRef.current?.focus(), 0);
  };

  const stepModal = (delta: number) => {
    const pool = selectedIndex >= 0 ? filteredPosts : dataset.posts;
    if (!pool.length || !selectedPost) return;
    const currentIdx = pool.findIndex((p) => p.id === selectedPost.id);
    const nextIdx = (currentIdx + delta + pool.length) % pool.length;
    setSelectedPostId(pool[nextIdx].id);
  };

  useEffect(() => {
    const onScroll = () => {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      setScrollProgress(h > 0 ? Math.min(100, Math.max(0, (window.scrollY / h) * 100)) : 0);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  useEffect(() => {
    if (!selectedPostId) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') closeModal();
      if (e.key === 'ArrowRight') stepModal(1);
      if (e.key === 'ArrowLeft') stepModal(-1);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [selectedPostId, selectedIndex, filteredPosts]);

  const activeStage = PIPELINE_STAGES[activePipelineIdx];

  return (
    <div className="min-h-screen bg-[#F7F4EE] text-[#151413]">
      {/* Subtle top reading hairline */}
      <div
        aria-hidden="true"
        className="fixed top-0 left-0 right-0 h-[2px] z-50 bg-transparent no-print"
      >
        <div
          className="h-full bg-[#B84314] transition-[width] duration-150"
          style={{ width: `${scrollProgress}%` }}
        />
      </div>

      {/* Focused, Calm Navigation (4 anchor links + 1 direct CTA) */}
      <header className="sticky top-0 z-40 bg-[#F7F4EE]/95 backdrop-blur-sm border-b border-[#E5DFD3]">
        <div className="max-w-6xl mx-auto px-5 sm:px-8 h-16 flex items-center justify-between gap-4">
          <a
            href="#top"
            className="flex items-baseline gap-2.5 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314] rounded-sm"
          >
            <span className="font-editorial text-2xl tracking-tight text-[#151413]">Gaurav</span>
            <span className="font-mono-tech text-[11px] uppercase tracking-[0.14em] text-[#57534E] hidden sm:inline">
              Gita Participant
            </span>
          </a>

          <nav aria-label="Primary Navigation" className="hidden md:flex items-center gap-7 text-sm font-medium text-[#57534E]">
            <a href="#work" className="hover:text-[#151413] transition-colors">
              Live Work
            </a>
            <a href="#role-fit" className="hover:text-[#151413] transition-colors">
              Role Fit
            </a>
            <a href="#pipeline" className="hover:text-[#151413] transition-colors">
              AI Pipeline
            </a>
            <a href="#commitment" className="hover:text-[#151413] transition-colors">
              Commitment
            </a>
            <a
              href="#contact"
              className="ml-2 px-4 py-2 bg-[#151413] text-[#F7F4EE] text-xs font-mono-tech uppercase tracking-[0.12em] rounded-sm hover:bg-[#B84314] transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314] focus-visible:ring-offset-2 focus-visible:ring-offset-[#F7F4EE]"
            >
              Contact &amp; Dossier
            </a>
          </nav>

          <button
            type="button"
            aria-label={mobileMenuOpen ? 'Close navigation menu' : 'Open navigation menu'}
            aria-expanded={mobileMenuOpen}
            onClick={() => setMobileMenuOpen((v) => !v)}
            className="md:hidden inline-flex items-center justify-center w-10 h-10 border border-[#E5DFD3] bg-[#FDFBF7] text-[#151413] rounded-sm focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314]"
          >
            <span className="font-mono-tech text-xs">{mobileMenuOpen ? '✕' : '≡'}</span>
          </button>
        </div>

        {mobileMenuOpen && (
          <nav
            aria-label="Mobile Navigation"
            className="md:hidden border-t border-[#E5DFD3] bg-[#FDFBF7] px-5 py-4 flex flex-col gap-3 text-sm font-medium"
          >
            <a href="#work" onClick={() => setMobileMenuOpen(false)} className="py-1.5 text-[#151413]">
              Live Work
            </a>
            <a href="#role-fit" onClick={() => setMobileMenuOpen(false)} className="py-1.5 text-[#151413]">
              Role Fit
            </a>
            <a href="#pipeline" onClick={() => setMobileMenuOpen(false)} className="py-1.5 text-[#151413]">
              AI Pipeline
            </a>
            <a href="#commitment" onClick={() => setMobileMenuOpen(false)} className="py-1.5 text-[#151413]">
              Commitment
            </a>
            <a
              href="#contact"
              onClick={() => setMobileMenuOpen(false)}
              className="mt-1 py-2.5 text-center bg-[#151413] text-[#F7F4EE] font-mono-tech text-xs uppercase tracking-[0.12em] rounded-sm"
            >
              Contact &amp; Dossier
            </a>
          </nav>
        )}
      </header>

      <main id="top">
        {/* SECTION 1: EDITORIAL HERO */}
        <section className="max-w-6xl mx-auto px-5 sm:px-8 pt-12 sm:pt-16 pb-16 sm:pb-24 border-b border-[#E5DFD3]">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-start">
            <div className="lg:col-span-7 space-y-6">
              <p className="font-mono-tech text-[11px] sm:text-xs uppercase tracking-[0.14em] text-[#B84314] font-medium">
                APPLICATION PORTFOLIO · 7-DAY SOCIAL MEDIA BOOTCAMP · GITA PARTICIPANT
              </p>

              <h1 className="font-editorial text-4xl sm:text-6xl lg:text-[64px] leading-[1.04] tracking-[-0.015em] text-[#151413]">
                Stopping the endless loop of “just one more condition.”
              </h1>

              <p className="text-base sm:text-lg text-[#57534E] font-medium leading-relaxed border-l-2 border-[#B84314] pl-4">
                “शर्तें कभी पूरी नहीं होतीं, क्योंकि शर्त रखने वाला नहीं बदलता।” — A single sharp reel or
                poster can interrupt the scroll long enough for genuine self-observation.
              </p>

              <p className="text-base sm:text-[17px] text-[#151413]/90 leading-relaxed max-w-2xl">
                I am <strong>Gaurav</strong> — a Gita Samagam participant actively running{' '}
                <a
                  href={profileData.pages.truthwarrior999.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="underline decoration-[#B84314]/50 underline-offset-4 hover:decoration-[#B84314] font-medium"
                >
                  @truthwarrior999
                </a>{' '}
                and{' '}
                <a
                  href={profileData.pages.solvermindset.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="underline decoration-[#B84314]/50 underline-offset-4 hover:decoration-[#B84314] font-medium"
                >
                  @solvermindset
                </a>
                , combining video editing, graphic design, and AI workflows (Claude, ChatGPT, Grok,
                Gemini) to turn clarity into scroll-stopping social media content.
              </p>

              <div className="flex flex-wrap items-center gap-3.5 pt-2">
                <a
                  href="#work"
                  className="inline-flex items-center justify-center px-6 py-3 bg-[#B84314] text-[#FDFBF7] text-sm font-semibold rounded-sm hover:bg-[#9A3610] transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314] focus-visible:ring-offset-2 focus-visible:ring-offset-[#F7F4EE]"
                >
                  Explore Live Work
                </a>
                <a
                  href="#commitment"
                  className="inline-flex items-center justify-center px-6 py-3 bg-[#FDFBF7] text-[#151413] text-sm font-semibold border border-[#E5DFD3] rounded-sm hover:border-[#151413] transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314]"
                >
                  Why This Bootcamp
                </a>
              </div>

              {/* Clean 2-Page Live Identity Strip */}
              <div className="pt-6 grid grid-cols-1 sm:grid-cols-2 gap-3.5 max-w-xl">
                <a
                  href={profileData.pages.solvermindset.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="group p-3.5 bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm hover:border-[#B84314] transition-colors"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-mono-tech text-xs font-medium text-[#151413]">
                      @solvermindset
                    </span>
                    <span className="font-mono-tech text-[11px] text-[#B84314]">Instagram ↗</span>
                  </div>
                  <p className="mt-1 text-xs text-[#57534E]">
                    Gaurav | Acharya Prashant Gita · 2.5L views / 30d
                  </p>
                </a>

                <a
                  href={profileData.pages.truthwarrior999.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="group p-3.5 bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm hover:border-[#B84314] transition-colors"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-mono-tech text-xs font-medium text-[#151413]">
                      @truthwarrior999
                    </span>
                    <span className="font-mono-tech text-[11px] text-[#B84314]">Instagram ↗</span>
                  </div>
                  <p className="mt-1 text-xs text-[#57534E]">
                    Acharya Prashant Editorial Reels &amp; Posters
                  </p>
                </a>
              </div>
            </div>

            {/* Asymmetric Featured 9:16 Screening Card */}
            <div className="lg:col-span-5 flex justify-center lg:justify-end">
              <div className="w-full max-w-[330px] bg-[#11100F] text-[#F7F4EE] p-3 border border-[#2A2825] rounded-sm shadow-xl">
                <div className="flex items-center justify-between px-1 pb-2.5 text-[11px] font-mono-tech uppercase tracking-[0.12em] text-[#A8A29E]">
                  <span>Featured Screening · 9:16</span>
                  <span className="text-[#E07A4F]">{featuredPost.verifiedMetric || 'Live Slot'}</span>
                </div>
                <button
                  type="button"
                  onClick={(e) => openModal(featuredPost, e.currentTarget)}
                  className="group relative block w-full text-left overflow-hidden rounded-[2px] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314]"
                  aria-label={`Open ${featuredPost.title} in Dark-Room Screening Modal`}
                >
                  <div className="aspect-[9/16] w-full bg-[#151413] overflow-hidden">
                    <img
                      src={featuredPost.localThumbnail}
                      alt={`${featuredPost.title} — @${featuredPost.handle}`}
                      className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-[1.02]"
                    />
                  </div>
                  <div className="absolute inset-x-0 bottom-0 p-4 bg-gradient-to-t from-[#11100F] via-[#11100F]/85 to-transparent">
                    <div className="flex items-center justify-between gap-2">
                      <div>
                        <p className="font-mono-tech text-[10px] uppercase tracking-[0.14em] text-[#E07A4F]">
                          @{featuredPost.handle} · {featuredPost.mediaType}
                        </p>
                        <p className="font-editorial text-2xl text-[#F7F4EE] leading-tight mt-0.5">
                          {featuredPost.title}
                        </p>
                      </div>
                      <span className="shrink-0 px-2.5 py-1.5 bg-[#F7F4EE] text-[#11100F] font-mono-tech text-[10px] uppercase tracking-[0.1em] rounded-[2px] group-hover:bg-[#B84314] group-hover:text-[#FDFBF7] transition-colors">
                        Inspect
                      </span>
                    </div>
                  </div>
                </button>
              </div>
            </div>
          </div>
        </section>

        {/* SECTION 2: LIVE WORK SHOWCASE */}
        <section id="work" className="max-w-6xl mx-auto px-5 sm:px-8 py-16 sm:py-24 border-b border-[#E5DFD3]">
          <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-10">
            <div>
              <p className="font-mono-tech text-xs uppercase tracking-[0.14em] text-[#B84314]">
                SECTION 02 · LIVE WORK ARCHIVE
              </p>
              <h2 className="font-editorial text-3xl sm:text-5xl text-[#151413] mt-2">
                Reels &amp; Posters from Both Pages
              </h2>
            </div>
            <p className="text-sm text-[#57534E] max-w-md leading-relaxed">
              Click any piece to open the dark-room screening dossier with craft breakdown, tools
              used, and direct Instagram access.
            </p>
          </div>

          {/* Dual-Page Context Header */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
            <div className="p-5 bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm">
              <div className="flex items-center justify-between gap-3">
                <h3 className="font-mono-tech text-sm font-medium text-[#151413]">@solvermindset</h3>
                <a
                  href={profileData.pages.solvermindset.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-mono-tech text-xs text-[#B84314] hover:underline"
                >
                  Open Profile ↗
                </a>
              </div>
              <p className="text-sm text-[#57534E] mt-2 leading-relaxed">
                {profileData.pages.solvermindset.angle}
              </p>
              <p className="font-mono-tech text-[11px] text-[#151413] mt-3 pt-2.5 border-t border-[#E5DFD3]">
                Verified snapshot: {profileData.pages.solvermindset.verifiedSnapshot}
              </p>
            </div>

            <div className="p-5 bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm">
              <div className="flex items-center justify-between gap-3">
                <h3 className="font-mono-tech text-sm font-medium text-[#151413]">@truthwarrior999</h3>
                <a
                  href={profileData.pages.truthwarrior999.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-mono-tech text-xs text-[#B84314] hover:underline"
                >
                  Open Profile ↗
                </a>
              </div>
              <p className="text-sm text-[#57534E] mt-2 leading-relaxed">
                {profileData.pages.truthwarrior999.angle}
              </p>
              <p className="font-mono-tech text-[11px] text-[#57534E] mt-3 pt-2.5 border-t border-[#E5DFD3]">
                Focus: {profileData.pages.truthwarrior999.audienceFocus}
              </p>
            </div>
          </div>

          {/* Honest Tier-3 Sync Notice (Zero Fabrication Transparency) */}
          {dataset.meta.syncStatus !== 'live_synced' && (
            <div className="mb-8 px-4 py-3 bg-[#FDFBF7] border-l-2 border-[#B84314] border-y border-r border-[#E5DFD3] text-xs sm:text-sm text-[#57534E] flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <p>
                <strong className="text-[#151413]">Zero-Fabrication Notice:</strong> Instagram’s
                login wall blocked automated scraping during build. Verified{' '}
                <span className="font-mono-tech text-[#151413]">@solvermindset</span> titles/metrics
                and reserved <span className="font-mono-tech text-[#151413]">@truthwarrior999</span>{' '}
                slots are shown below using editorial specimen plates — run{' '}
                <code className="font-mono-tech text-[#151413] bg-[#F7F4EE] px-1.5 py-0.5 rounded">
                  npm run sync:ig
                </code>{' '}
                to pull live WebP thumbnails and permalinks in under 2 minutes.
              </p>
            </div>
          )}

          {/* Interactive 5-Tab Filter Bar */}
          <div
            role="tablist"
            aria-label="Filter showcase by page or format"
            className="flex flex-wrap gap-2 mb-8"
          >
            {(
              [
                ['all', 'All Work'],
                ['truthwarrior999', '@truthwarrior999'],
                ['solvermindset', '@solvermindset'],
                ['reels', 'Reels & Video'],
                ['posters', 'Posters & Graphics'],
              ] as [FilterKey, string][]
            ).map(([key, label]) => {
              const active = activeFilter === key;
              return (
                <button
                  key={key}
                  role="tab"
                  type="button"
                  aria-selected={active}
                  onClick={() => setActiveFilter(key)}
                  className={`px-4 py-2 text-xs font-mono-tech uppercase tracking-[0.1em] rounded-sm border transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314] ${
                    active
                      ? 'bg-[#151413] text-[#F7F4EE] border-[#151413]'
                      : 'bg-[#FDFBF7] text-[#57534E] border-[#E5DFD3] hover:border-[#151413] hover:text-[#151413]'
                  }`}
                >
                  {label}
                </button>
              );
            })}
          </div>

          {/* Curated Asymmetric Editorial Grid preserving natural 9:16 and 4:5 ratios */}
          <div className="columns-1 sm:columns-2 lg:columns-3 gap-6 space-y-6">
            {filteredPosts.map((post) => {
              const ratioClass =
                post.aspectRatio === '9:16'
                  ? 'aspect-[9/16]'
                  : post.aspectRatio === '1:1'
                  ? 'aspect-square'
                  : 'aspect-[4/5]';
              return (
                <article
                  key={post.id}
                  className="break-inside-avoid bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm overflow-hidden editorial-card"
                >
                  <button
                    type="button"
                    onClick={(e) => openModal(post, e.currentTarget)}
                    className="block w-full text-left focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#B84314]"
                    aria-label={`Inspect ${post.title} from @${post.handle}`}
                  >
                    <div className={`${ratioClass} w-full bg-[#151413] overflow-hidden relative`}>
                      <img
                        src={post.localThumbnail}
                        alt={`${post.title} (${post.mediaType}) — @${post.handle}`}
                        loading="lazy"
                        className="w-full h-full object-cover"
                      />
                    </div>
                    <div className="p-4 sm:p-5 space-y-2.5">
                      <div className="flex items-center justify-between gap-2 font-mono-tech text-[11px] uppercase tracking-[0.1em]">
                        <span className="text-[#B84314]">@{post.handle}</span>
                        <span className="text-[#57534E]">
                          {post.mediaType}
                          {post.verifiedMetric ? ` · ${post.verifiedMetric}` : ''}
                        </span>
                      </div>

                      <h3 className="font-editorial text-2xl text-[#151413] leading-snug">
                        {post.title}
                      </h3>

                      {post.hindiTitle && (
                        <p className="text-xs text-[#57534E]">{post.hindiTitle}</p>
                      )}

                      <div className="flex flex-wrap gap-1.5 pt-1">
                        {post.categoryTags.slice(0, 2).map((tag) => (
                          <span
                            key={tag}
                            className="px-2 py-0.5 text-[11px] font-mono-tech bg-[#F7F4EE] text-[#57534E] border border-[#E5DFD3] rounded-[2px]"
                          >
                            {tag}
                          </span>
                        ))}
                      </div>
                    </div>
                  </button>
                </article>
              );
            })}
          </div>
        </section>

        {/* SECTION 3: BUILT FOR THE ROLE — REQUIREMENT-TO-PROOF MATRIX */}
        <section id="role-fit" className="max-w-6xl mx-auto px-5 sm:px-8 py-16 sm:py-24 border-b border-[#E5DFD3]">
          <div className="max-w-2xl mb-12">
            <p className="font-mono-tech text-xs uppercase tracking-[0.14em] text-[#B84314]">
              SECTION 03 · ROLE ALIGNMENT MATRIX
            </p>
            <h2 className="font-editorial text-3xl sm:text-5xl text-[#151413] mt-2">
              Built for the Foundation’s Exact Requirements
            </h2>
            <p className="text-sm sm:text-base text-[#57534E] mt-3 leading-relaxed">
              No self-assigned percentage bars or vague claims — each core responsibility from the
              Bootcamp brief mapped directly to how I work today.
            </p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {ROLE_PROOF_CARDS.map((card) => (
              <div
                key={card.index}
                className="bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm p-6 sm:p-7 flex flex-col justify-between"
              >
                <div>
                  <div className="flex items-center justify-between border-b border-[#E5DFD3] pb-3 mb-5">
                    <span className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#B84314]">
                      {card.requirement}
                    </span>
                    <span className="font-editorial text-xl text-[#57534E]">{card.index}</span>
                  </div>
                  <h3 className="font-editorial text-2xl sm:text-[28px] leading-tight text-[#151413] mb-3">
                    {card.headline}
                  </h3>
                  <p className="text-sm text-[#57534E] leading-relaxed">{card.body}</p>
                </div>
                <p className="mt-6 pt-4 border-t border-[#E5DFD3] text-xs font-mono-tech text-[#151413] leading-relaxed">
                  {card.proof}
                </p>
              </div>
            ))}
          </div>
        </section>

        {/* SECTION 4: INSIDE MY AI-TO-REEL & POSTER PIPELINE */}
        <section id="pipeline" className="max-w-6xl mx-auto px-5 sm:px-8 py-16 sm:py-24 border-b border-[#E5DFD3]">
          <div className="max-w-2xl mb-10">
            <p className="font-mono-tech text-xs uppercase tracking-[0.14em] text-[#B84314]">
              SECTION 04 · PRODUCTION WORKFLOW
            </p>
            <h2 className="font-editorial text-3xl sm:text-5xl text-[#151413] mt-2">
              Inside My AI-to-Reel &amp; Poster Pipeline
            </h2>
            <p className="text-sm sm:text-base text-[#57534E] mt-3 leading-relaxed">
              Select any stage below to inspect how raw observations become finished, mobile-checked
              social media work.
            </p>
          </div>

          {/* Interactive 4-Stage Stepped Rail */}
          <div
            role="tablist"
            aria-label="Production Pipeline Stages"
            className="grid grid-cols-2 lg:grid-cols-4 gap-3 mb-6"
          >
            {PIPELINE_STAGES.map((stage, idx) => {
              const active = idx === activePipelineIdx;
              return (
                <button
                  key={stage.id}
                  role="tab"
                  type="button"
                  aria-selected={active}
                  onClick={() => setActivePipelineIdx(idx)}
                  className={`p-4 text-left border rounded-sm transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314] ${
                    active
                      ? 'bg-[#151413] text-[#F7F4EE] border-[#151413]'
                      : 'bg-[#FDFBF7] text-[#151413] border-[#E5DFD3] hover:border-[#151413]'
                  }`}
                >
                  <span
                    className={`block font-mono-tech text-[11px] uppercase tracking-[0.14em] ${
                      active ? 'text-[#E07A4F]' : 'text-[#B84314]'
                    }`}
                  >
                    {stage.number} / Stage
                  </span>
                  <span className="block font-semibold text-sm mt-1 leading-snug">
                    {stage.title}
                  </span>
                </button>
              );
            })}
          </div>

          {/* Active Stage Dossier Panel */}
          <div
            role="tabpanel"
            aria-live="polite"
            className="bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm p-6 sm:p-9 grid grid-cols-1 lg:grid-cols-12 gap-8"
          >
            <div className="lg:col-span-7 space-y-5">
              <div className="flex items-baseline gap-3">
                <span className="font-mono-tech text-xs text-[#B84314] uppercase tracking-[0.14em]">
                  {activeStage.number} /
                </span>
                <h3 className="font-editorial text-3xl sm:text-4xl text-[#151413]">
                  {activeStage.title}
                </h3>
              </div>
              <p className="text-base text-[#151413]/90 leading-relaxed">{activeStage.summary}</p>
              <ul className="space-y-3 pt-1">
                {activeStage.details.map((item) => (
                  <li key={item} className="flex items-start gap-3 text-sm text-[#57534E] leading-relaxed">
                    <span className="mt-2 w-1.5 h-1.5 rounded-full bg-[#B84314] shrink-0" />
                    <span>{item}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="lg:col-span-5 lg:border-l lg:border-[#E5DFD3] lg:pl-8 flex flex-col justify-between gap-6">
              <div>
                <p className="font-mono-tech text-[11px] uppercase tracking-[0.14em] text-[#57534E] mb-3">
                  Grounded Tools Used Here
                </p>
                <div className="flex flex-wrap gap-2">
                  {activeStage.tools.map((tool) => (
                    <span
                      key={tool}
                      className="px-3 py-1.5 text-xs font-mono-tech bg-[#F7F4EE] text-[#151413] border border-[#E5DFD3] rounded-sm"
                    >
                      {tool}
                    </span>
                  ))}
                </div>
              </div>

              <div className="p-4 bg-[#F7F4EE] border border-[#E5DFD3] rounded-sm">
                <p className="font-mono-tech text-[11px] uppercase tracking-[0.14em] text-[#B84314]">
                  {activeStage.checkLabel}
                </p>
                <p className="text-sm text-[#151413] font-medium mt-1.5 leading-relaxed">
                  {activeStage.checkValue}
                </p>
              </div>
            </div>
          </div>
        </section>

        {/* SECTION 5: COMMITMENT LETTER (max ~65ch single-column literary block) */}
        <section id="commitment" className="max-w-6xl mx-auto px-5 sm:px-8 py-16 sm:py-24 border-b border-[#E5DFD3]">
          <div className="max-w-[65ch] mx-auto">
            <p className="font-mono-tech text-xs uppercase tracking-[0.14em] text-[#B84314]">
              SECTION 05 · COMMITMENT LETTER
            </p>
            <h2 className="font-editorial text-3xl sm:text-5xl text-[#151413] mt-2 mb-8">
              Why I Want to Be in This 7-Day Bootcamp
            </h2>

            <div className="space-y-5 text-base sm:text-[17px] text-[#151413]/90 leading-[1.75]">
              <p>
                Attending Acharya Prashant’s Gita sessions changed how I look at my own excuses.
                Before that, it was easy to hide behind the next milestone — the next exam, the next
                skill, the next convenient month. Seeing that the condition-setter itself never
                changes made one thing plain: if clarity matters, it has to show up in what I build
                and commit to right now.
              </p>

              <p>
                That is why I started editing reels and designing posters on{' '}
                <strong>@truthwarrior999</strong> and <strong>@solvermindset</strong> — not to
                collect vanity numbers, but to test whether short-form media can serve truth instead
                of feeding distraction. A well-placed 30-second video cannot replace deep study, yet
                it can stop someone mid-scroll and point them toward{' '}
                <a
                  href={profileData.candidate.foundationUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="underline decoration-[#B84314]/60 underline-offset-4 hover:decoration-[#B84314]"
                >
                  acharyaprashant.org
                </a>{' '}
                and their own honest inquiry.
              </p>

              <p>
                I am not applying to the <strong>7-Day Free Online Social Media Bootcamp</strong> to
                pretend I already know everything. I am eager to join specifically to learn how the
                Foundation thinks about editorial precision, AI production standards, and team
                feedback — and to shed whatever habits in my current editing still get in the way of
                clarity.
              </p>

              <p>
                For all seven days, I commit to full attendance, punctual project submissions, and
                direct accountability. If selected to contribute to PrashantAdvait Foundation’s
                social media team afterward, I am ready to put my full effort, technical discipline,
                and daily consistency behind the Gita Mission.
              </p>
            </div>

            <div className="mt-10 pt-6 border-t border-[#E5DFD3] flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div>
                <p className="font-editorial text-2xl text-[#151413]">{profileData.candidate.name}</p>
                <p className="text-xs font-mono-tech text-[#57534E]">
                  Gita Participant · {profileData.candidate.education}
                </p>
              </div>
              <p className="text-xs font-mono-tech text-[#57534E]">
                {profileData.candidate.location}
              </p>
            </div>
          </div>
        </section>
      </main>

      {/* SECTION 6: REVIEWER QUICK-ACTIONS & CONTACT FOOTER */}
      <footer id="contact" className="max-w-6xl mx-auto px-5 sm:px-8 py-14 sm:py-20">
        <div className="bg-[#FDFBF7] border border-[#E5DFD3] rounded-sm p-6 sm:p-10">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-8 pb-8 border-b border-[#E5DFD3]">
            <div>
              <p className="font-mono-tech text-xs uppercase tracking-[0.14em] text-[#B84314]">
                SECTION 06 · REVIEWER QUICK-ACTIONS
              </p>
              <h2 className="font-editorial text-3xl sm:text-4xl text-[#151413] mt-2">
                Contact &amp; One-Page Dossier
              </h2>
              <p className="text-sm text-[#57534E] mt-2">
                {profileData.candidate.location} · {profileData.candidate.availability}
              </p>
            </div>

            <div className="flex flex-wrap gap-3 no-print">
              <button
                type="button"
                onClick={() => window.print()}
                className="px-5 py-2.5 bg-[#151413] text-[#F7F4EE] text-xs font-mono-tech uppercase tracking-[0.12em] rounded-sm hover:bg-[#B84314] transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#B84314]"
              >
                Print / Save 1-Page Dossier
              </button>
              <a
                href={`mailto:${profileData.candidate.email}?subject=PAF%207-Day%20Social%20Media%20Bootcamp%20%E2%80%94%20Gaurav`}
                className="px-5 py-2.5 bg-[#FDFBF7] text-[#151413] border border-[#E5DFD3] text-xs font-mono-tech uppercase tracking-[0.12em] rounded-sm hover:border-[#151413] transition-colors"
              >
                Email Gaurav
              </a>
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 pt-8 text-sm">
            <div>
              <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#57534E]">
                Email
              </p>
              <a
                href={`mailto:${profileData.candidate.email}`}
                className="mt-1.5 block font-medium text-[#151413] hover:text-[#B84314] break-all"
              >
                {profileData.candidate.email}
              </a>
            </div>

            <div>
              <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#57534E]">
                Phone / WhatsApp
              </p>
              <p className="mt-1.5 text-[#151413] font-medium">
                {profileData.candidate.phone || 'Editable in src/data/profile.json'}
              </p>
            </div>

            <div>
              <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#57534E]">
                Instagram Pages
              </p>
              <div className="mt-1.5 flex flex-col gap-1">
                <a
                  href={profileData.pages.truthwarrior999.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-medium text-[#151413] hover:text-[#B84314]"
                >
                  @truthwarrior999 ↗
                </a>
                <a
                  href={profileData.pages.solvermindset.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="font-medium text-[#151413] hover:text-[#B84314]"
                >
                  @solvermindset ↗
                </a>
              </div>
            </div>

            <div>
              <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#57534E]">
                Languages &amp; Base
              </p>
              <p className="mt-1.5 text-[#151413] font-medium">
                {profileData.candidate.languages.join(' · ')}
              </p>
              <p className="text-xs text-[#57534E] mt-0.5">{profileData.candidate.location}</p>
            </div>
          </div>
        </div>
      </footer>

      {/* DARK-ROOM SCREENING MODAL (#11100F) */}
      {selectedPost && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={`Screening Dossier: ${selectedPost.title}`}
          className="fixed inset-0 z-50 bg-[#11100F]/92 backdrop-blur-sm flex items-center justify-center p-3 sm:p-6 overflow-y-auto"
          onClick={(e) => {
            if (e.target === e.currentTarget) closeModal();
          }}
        >
          <div className="w-full max-w-4xl bg-[#11100F] text-[#F7F4EE] border border-[#2C2926] rounded-sm overflow-hidden shadow-2xl my-auto">
            {/* Modal Top Bar */}
            <div className="flex items-center justify-between px-4 sm:px-6 py-3.5 border-b border-[#2C2926]">
              <div className="flex items-center gap-3 font-mono-tech text-xs uppercase tracking-[0.12em]">
                <span className="text-[#E07A4F]">@{selectedPost.handle}</span>
                <span className="text-[#78716C]">·</span>
                <span className="text-[#A8A29E]">{selectedPost.mediaType}</span>
              </div>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => stepModal(-1)}
                  aria-label="Previous work item"
                  className="px-2.5 py-1 border border-[#2C2926] text-xs font-mono-tech text-[#D6D3D1] hover:border-[#F7F4EE] rounded-[2px]"
                >
                  ← Prev
                </button>
                <button
                  type="button"
                  onClick={() => stepModal(1)}
                  aria-label="Next work item"
                  className="px-2.5 py-1 border border-[#2C2926] text-xs font-mono-tech text-[#D6D3D1] hover:border-[#F7F4EE] rounded-[2px]"
                >
                  Next →
                </button>
                <button
                  type="button"
                  onClick={closeModal}
                  aria-label="Close screening modal"
                  className="ml-1 px-3 py-1 bg-[#F7F4EE] text-[#11100F] text-xs font-mono-tech uppercase tracking-[0.1em] rounded-[2px] hover:bg-[#B84314] hover:text-[#FDFBF7] transition-colors"
                >
                  Close (Esc)
                </button>
              </div>
            </div>

            {/* Modal Split Content */}
            <div className="grid grid-cols-1 md:grid-cols-12">
              <div className="md:col-span-5 bg-[#0A0909] p-5 flex items-center justify-center border-b md:border-b-0 md:border-r border-[#2C2926]">
                <div
                  className={`w-full max-w-[260px] overflow-hidden rounded-[2px] border border-[#2C2926] ${
                    selectedPost.aspectRatio === '9:16' ? 'aspect-[9/16]' : 'aspect-[4/5]'
                  }`}
                >
                  <img
                    src={selectedPost.localThumbnail}
                    alt={`${selectedPost.title} — @${selectedPost.handle}`}
                    className="w-full h-full object-cover"
                  />
                </div>
              </div>

              <div className="md:col-span-7 p-5 sm:p-7 flex flex-col justify-between gap-6">
                <div className="space-y-5">
                  <div>
                    <div className="flex flex-wrap items-center gap-2 font-mono-tech text-[11px] text-[#A8A29E]">
                      <span>{selectedPost.date}</span>
                      {selectedPost.verifiedMetric && (
                        <>
                          <span>·</span>
                          <span className="text-[#E07A4F]">{selectedPost.verifiedMetric}</span>
                        </>
                      )}
                    </div>
                    <h3 className="font-editorial text-3xl sm:text-4xl text-[#F7F4EE] mt-1">
                      {selectedPost.title}
                    </h3>
                    {selectedPost.hindiTitle && (
                      <p className="text-sm text-[#A8A29E] mt-1">{selectedPost.hindiTitle}</p>
                    )}
                  </div>

                  <div>
                    <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#E07A4F] mb-1.5">
                      What Makes It Work
                    </p>
                    <p className="text-sm text-[#E7E5E4] leading-relaxed">
                      {selectedPost.craftNotes}
                    </p>
                  </div>

                  <div>
                    <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#A8A29E] mb-1.5">
                      Original Caption Excerpt
                    </p>
                    <p className="text-xs sm:text-sm text-[#A8A29E] leading-relaxed bg-[#181614] border border-[#2C2926] p-3 rounded-[2px]">
                      {selectedPost.captionExcerpt}
                    </p>
                  </div>

                  <div>
                    <p className="font-mono-tech text-[11px] uppercase tracking-[0.12em] text-[#A8A29E] mb-2">
                      Tools &amp; Craft Stack
                    </p>
                    <div className="flex flex-wrap gap-1.5">
                      {selectedPost.toolsUsed.map((tool) => (
                        <span
                          key={tool}
                          className="px-2.5 py-1 text-[11px] font-mono-tech bg-[#1C1A18] text-[#E7E5E4] border border-[#2C2926] rounded-[2px]"
                        >
                          {tool}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="pt-4 border-t border-[#2C2926] flex flex-wrap items-center justify-between gap-3">
                  <span className="font-mono-tech text-[11px] text-[#78716C]">
                    Use ← / → keys to step · Esc to close
                  </span>
                  <a
                    href={selectedPost.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 px-4 py-2 bg-[#B84314] text-[#FDFBF7] text-xs font-mono-tech uppercase tracking-[0.12em] rounded-[2px] hover:bg-[#9A3610] transition-colors"
                  >
                    Open on Instagram ↗
                  </a>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
