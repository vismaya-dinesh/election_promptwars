# VoteSamajh (वोट समझ) 🇮🇳

VoteSamajh is a modern, interactive Indian Election Education web application. Designed with a "Democratic Saffron" aesthetic and a premium civic-tech feel, this project aims to demystify the Indian electoral process for citizens through engaging, accessible, and comprehensive modules.

The entire application is a self-contained Single Page Application (SPA) built into a **single HTML file** (`index.html`), utilizing vanilla JavaScript and embedded CSS — no external build tools, frameworks, or backend required!

## 🌟 Key Features

*   **🤖 AI Election Assistant**: Integrated with the Google Gemini API to provide instant, non-partisan answers to any questions about voting rights, polling procedures, and election laws.
*   **📚 Comprehensive Learning Modules**: A multi-step interactive wizard containing detailed guides on:
    *   Voter Registration & Eligibility (with an interactive Age Checker)
    *   How to Vote on Polling Day
    *   The Three-Tier Democratic Structure
    *   EVM & VVPAT Deep Dive (with a **fully functional, interactive EVM/VVPAT simulator**)
    *   The Vote Counting Process (featuring a live-simulated counting tally)
    *   The Model Code of Conduct (MCC) and Electoral Offenses
*   **✅ Interactive Quizzes**: Test your knowledge with built-in quizzes and earn a "Scholar" badge upon completion.
*   **📅 Electoral Timeline**: Visualize the historical progression and key milestones of the Indian electoral system.
*   **📖 Glossary**: Quick access to essential election terminology and jargon.
*   **📱 Fully Responsive**: A flexible split-panel layout that elegantly collapses into a mobile-friendly single column view.
*   **💾 Local State Persistence**: Your progress through modules, quiz scores, and earned badges are saved locally in your browser.

## 🚀 How to Run

1.  Clone this repository to your local machine.
    ```bash
    git clone https://github.com/vismaya-dinesh/election_promptwars.git
    ```
2.  Open the `index.html` file in any modern web browser.
3.  *Optional*: To use the AI chat feature, ensure the `CONFIG.API_KEY` inside the script section of `index.html` is populated with a valid Google Gemini API key.

## 🛠️ Technology Stack

*   **HTML5**: Semantic structure.
*   **CSS3**: Custom design system utilizing CSS variables, flexbox/grid layouts, glassmorphism, and keyframe animations.
*   **Vanilla JavaScript**: Custom hash-based router (`#home`, `#learn`, `#chat`, etc.), state management via `localStorage`, and asynchronous API integration.

## 🎨 Design System

The application employs a "Democratic Saffron" theme:
*   **Primary Accent**: Saffron/Amber (`#FF9933`)
*   **Secondary Accent**: India Green (`#138808`)
*   **Background**: Deep Navy (`#0D1B2A` / `#111F38`)
*   **Typography**: *Yatra One* for headings to provide a constitutional gravitas, and *Noto Sans* for clear, readable body text.
*   **Visuals**: Includes a subtly animated Ashoka Chakra in the background.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

---
*Democracy Explained. One Vote at a Time.*
