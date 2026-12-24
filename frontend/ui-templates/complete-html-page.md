---
title: UI Templates - Complete HTML Page
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# UI Templates - Complete HTML Page

```html
<!DOCTYPE html>
<html lang="en" data-bs-theme="light" id="htmlRoot">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Visual Features ยท UnifiedApp</title>

    <!-- Bootstrap 5 CSS (CDN) -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Font Awesome 6 (CDN) -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" rel="stylesheet">
    <!-- Chart.js (CDN) -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js">
    </script>

    <style>
        :root {
            --app-bg: #FAF9F6;
            --app-bg-rgb: 250, 249, 246;
            --app-surface: #FFFFFF;
            --app-surface-rgb: 255, 255, 255;
            --app-text: #1a1a2e;
            --app-text-secondary: #555;
            --app-border: #e0dcd5;
            --app-accent: #6c5ce7;
            --app-accent-rgb: 108, 92, 231;
            --app-shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.06);
            --app-shadow-md: 0 4px 16px rgba(0, 0, 0, 0.10);
            --app-shadow-lg: 0 8px 32px rgba(0, 0, 0, 0.14);
            --app-radius: 0.5rem;
            --app-transition: 0.3s ease;
            --app-grain-opacity: 0.03;
            --app-cursor-trail: none;
            --app-ambient-grad: radial-gradient(ellipse at 50% 50%, rgba(108, 92, 231, 0.04) 0%, transparent 70%);
            --app-card-pattern: none;
            --app-accent-hue: 255;
        }

        [data-bs-theme="dark"] {
            --app-bg: #1E1E2E;
            --app-bg-rgb: 30, 30, 46;
            --app-surface: #282840;
            --app-surface-rgb: 40, 40, 64;
            --app-text: #e0dff0;
            --app-text-secondary: #b0aec8;
            --app-border: #3a3a55;
            --app-accent: #a78bfa;
            --app-accent-rgb: 167, 139, 250;
            --app-shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.25);
            --app-shadow-md: 0 4px 16px rgba(0, 0, 0, 0.35);
            --app-shadow-lg: 0 8px 32px rgba(0, 0, 0, 0.45);
            --app-grain-opacity: 0.06;
            --app-cursor-trail: block;
            --app-ambient-grad: radial-gradient(ellipse at 50% 50%, rgba(167, 139, 250, 0.06) 0%, transparent 70%);
            --app-card-pattern: none;
            --app-accent-hue: 260;
        }

        * {
            box-sizing: border-box;
        }
        body {
            background-color: var(--app-bg);
            color: var(--app-text);
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            transition: background-color var(--app-transition), color var(--app-transition);
            margin: 0;
            padding: 0;
            min-height: 100vh;
            position: relative;
            overflow-x: hidden;
        }

        /* Grain texture overlay */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 9999;
            opacity: var(--app-grain-opacity);
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='1'/%3E%3C/svg%3E");
            background-repeat: repeat;
            background-size: 200px 200px;
        }

        /* Cursor trail (dark mode only) */
        #cursorTrail {
            display: var(--app-cursor-trail);
            position: fixed;
            pointer-events: none;
            z-index: 9998;
            width: 300px;
            height: 300px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(167, 139, 250, 0.08) 0%, transparent 70%);
            transform: translate(-50%, -50%);
            transition: left 0.15s ease-out, top 0.15s ease-out;
        }

        /* Ambient light */
        #ambientLight {
            position: fixed;
            pointer-events: none;
            z-index: 0;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: var(--app-ambient-grad);
        }

        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: transparent;
        }
        ::-webkit-scrollbar-thumb {
            background: var(--app-border);
            border-radius: 3px;
            transition: background var(--app-transition);
        }
        ::-webkit-scrollbar-thumb:hover {
            background: var(--app-text-secondary);
        }

        /* Top bar slim loader */
        #topLoader {
            position: fixed;
            top: 0;
            left: 0;
            height: 2.5px;
            background: var(--app-accent);
            z-index: 10000;
            width: 0%;
            transition: width 0.6s ease;
            border-radius: 0 2px 2px 0;
            display: none;
        }
        #topLoader.active {
            display: block;
            width: 70%;
        }
        #topLoader.done {
            width: 100%;
            opacity: 0;
            transition: width 0.3s ease, opacity 0.4s ease;
        }

        /* Navbar */
        .app-navbar {
            position: sticky;
            top: 0;
            z-index: 1030;
            background: linear-gradient(180deg, rgba(var(--app-bg-rgb), 0.98) 0%, rgba(var(--app-bg-rgb), 0.92) 100%);
            border-bottom: 1px solid var(--app-border);
            backdrop-filter: blur(0px);
            -webkit-backdrop-filter: blur(0px);
            transition: backdrop-filter var(--app-transition), background var(--app-transition), box-shadow var(--app-transition);
            padding: 0.5rem 1rem;
        }
        .app-navbar.scrolled {
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            background: rgba(var(--app-bg-rgb), 0.78) !important;
            box-shadow: var(--app-shadow-sm);
        }
        .navbar-brand-icon {
            display: inline-block;
            transition: transform var(--app-transition);
        }
        .navbar-brand:hover .navbar-brand-icon {
            transform: rotate(-8deg) scale(1.1);
        }

        /* Notification bell */
        .notification-bell {
            position: relative;
            cursor: pointer;
            transition: transform 0.15s ease;
        }
        .notification-bell.swing {
            animation: bellSwing 0.6s ease-in-out;
        }
        @keyframes bellSwing {
            0%,
            100% {
                transform: rotate(0);
            }
            15% {
                transform: rotate(20deg);
            }
            30% {
                transform: rotate(-18deg);
            }
            45% {
                transform: rotate(14deg);
            }
            60% {
                transform: rotate(-10deg);
            }
            75% {
                transform: rotate(6deg);
            }
            90% {
                transform: rotate(-3deg);
            }
        }
        .badge-pop {
            animation: badgePop 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        @keyframes badgePop {
            0% {
                transform: scale(1);
            }
            50% {
                transform: scale(1.35);
            }
            100% {
                transform: scale(1);
            }
        }

        /* Quick search ping */
        .search-input:focus {
            box-shadow: 0 0 0 3px rgba(var(--app-accent-rgb), 0.3);
            animation: pingRing 0.6s ease-out;
        }
        @keyframes pingRing {
            0% {
                box-shadow: 0 0 0 0px rgba(var(--app-accent-rgb), 0.6);
            }
            100% {
                box-shadow: 0 0 0 14px rgba(var(--app-accent-rgb), 0);
            }
        }

        /* Sidebar */
        .app-sidebar {
            position: fixed;
            top: 56px;
            left: 0;
            bottom: 0;
            width: 240px;
            background: var(--app-surface);
            border-right: 1px solid var(--app-border);
            z-index: 1020;
            transition: transform var(--app-transition), width var(--app-transition);
            overflow-y: auto;
            padding: 0.75rem 0;
            box-shadow: var(--app-shadow-sm);
        }
        .app-sidebar.collapsed {
            transform: translateX(-100%);
        }
        @media (max-width: 768px) {
            .app-sidebar {
                transform: translateX(-100%);
                width: 260px;
            }
            .app-sidebar.mobile-open {
                transform: translateX(0);
            }
        }
        .sidebar-item {
            display: flex;
            align-items: center;
            padding: 0.6rem 1.2rem;
            color: var(--app-text);
            text-decoration: none;
            transition: all 0.2s ease;
            border-radius: 0;
            margin: 2px 0.5rem;
            border-radius: var(--app-radius);
            position: relative;
        }
        .sidebar-item:hover {
            background: rgba(var(--app-accent-rgb), 0.08);
            padding-left: 1.5rem;
        }
        .sidebar-item.active {
            background: rgba(var(--app-accent-rgb), 0.14);
            color: var(--app-accent);
            font-weight: 600;
        }
        .sidebar-item i {
            width: 22px;
            margin-right: 10px;
            text-align: center;
            transition: transform 0.25s ease;
        }
        .sidebar-item:hover i {
            transform: scale(1.18);
        }

        /* Main content */
        .main-content {
            margin-left: 240px;
            padding: 1.5rem;
            transition: margin var(--app-transition);
            position: relative;
            z-index: 1;
        }
        @media (max-width: 768px) {
            .main-content {
                margin-left: 0;
            }
        }
        .content-entrance {
            animation: contentFadeIn 0.35s ease-out;
        }
        @keyframes contentFadeIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* Cards */
        .app-card {
            background: var(--app-surface);
            border: 1px solid var(--app-border);
            border-radius: var(--app-radius);
            padding: 1.25rem;
            box-shadow: var(--app-shadow-sm);
            transition: all var(--app-transition);
            position: relative;
            overflow: hidden;
            cursor: default;
        }
        .app-card:hover {
            box-shadow: var(--app-shadow-md);
            border-color: var(--app-accent);
            transform: translateY(-1px);
        }
        .app-card.tilt-card {
            transform-style: preserve-3d;
            perspective: 800px;
            transition: transform 0.1s ease-out, box-shadow var(--app-transition), border-color var(--app-transition);
        }
        .app-card .card-bg-pattern {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            opacity: 0.025;
            background-image: radial-gradient(circle, var(--app-text) 1px, transparent 1px);
            background-size: 18px 18px;
            z-index: 0;
        }

        /* Buttons */
        .btn {
            border-radius: var(--app-radius);
            position: relative;
            overflow: hidden;
            transition: all 0.2s ease;
        }
        .btn:active {
            transform: scale(0.97);
        }
        .btn:active::after {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            animation: ripple 0.5s ease-out;
        }
        @keyframes ripple {
            to {
                width: 300px;
                height: 300px;
                opacity: 0;
            }
        }
        .btn .btn-icon {
            display: inline-block;
            transition: transform 0.2s ease;
        }
        .btn:hover .btn-icon {
            transform: translateY(-3px) scale(1.1);
        }
        .btn:disabled,
        .btn.disabled {
            filter: blur(0.3px);
            opacity: 0.55;
            pointer-events: none;
        }

        /* Form inputs */
        .form-floating-custom {
            position: relative;
            margin-bottom: 1rem;
        }
        .form-floating-custom input,
        .form-floating-custom textarea,
        .form-floating-custom select {
            width: 100%;
            padding: 0.9rem 0.75rem 0.5rem;
            border: 2px solid var(--app-border);
            border-radius: var(--app-radius);
            background: var(--app-surface);
            color: var(--app-text);
            transition: all 0.25s ease;
            font-size: 0.95rem;
            outline: none;
        }
        .form-floating-custom label {
            position: absolute;
            left: 0.85rem;
            top: 0.7rem;
            font-size: 0.9rem;
            color: var(--app-text-secondary);
            pointer-events: none;
            transition: all 0.25s ease;
            background: transparent;
            padding: 0 4px;
        }
        .form-floating-custom input:focus,
        .form-floating-custom textarea:focus,
        .form-floating-custom select:focus {
            border-color: var(--app-accent);
            box-shadow: 0 0 0 4px rgba(var(--app-accent-rgb), 0.15);
        }
        .form-floating-custom input:focus+label,
        .form-floating-custom input.filled+label,
        .form-floating-custom textarea:focus+label,
        .form-floating-custom textarea.filled+label {
            top: -0.55rem;
            left: 0.65rem;
            font-size: 0.72rem;
            color: var(--app-accent);
            background: var(--app-surface);
            font-weight: 600;
        }
        .form-floating-custom.error input {
            border-color: #e74c3c;
            animation: shake 0.4s ease;
        }
        @keyframes shake {
            0%,
            100% {
                transform: translateX(0);
            }
            20% {
                transform: translateX(-6px);
            }
            40% {
                transform: translateX(6px);
            }
            60% {
                transform: translateX(-4px);
            }
            80% {
                transform: translateX(4px);
            }
        }

        /* Character countdown */
        .char-countdown {
            font-size: 0.7rem;
            text-align: right;
            margin-top: 2px;
            transition: color 0.3s ease;
        }
        .char-countdown.warning {
            color: #f0a500;
        }
        .char-countdown.danger {
            color: #e74c3c;
        }

        /* Custom checkbox / radio */
        .custom-check {
            display: flex;
            align-items: center;
            gap: 8px;
            cursor: pointer;
            user-select: none;
        }
        .custom-check input {
            display: none;
        }
        .custom-check .checkmark {
            width: 20px;
            height: 20px;
            border: 2px solid var(--app-border);
            border-radius: 4px;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: all 0.25s ease;
            flex-shrink: 0;
        }
        .custom-check input:checked+.checkmark {
            background: var(--app-accent);
            border-color: var(--app-accent);
        }
        .custom-check .checkmark::after {
            content: '';
            width: 6px;
            height: 10px;
            border: solid white;
            border-width: 0 2px 2px 0;
            transform: rotate(45deg) scale(0);
            transition: transform 0.2s ease;
            margin-top: -2px;
        }
        .custom-check input:checked+.checkmark::after {
            transform: rotate(45deg) scale(1);
        }

        /* Status badges */
        .badge-status {
            padding: 0.35em 0.7em;
            border-radius: var(--app-radius);
            font-weight: 500;
            font-size: 0.78rem;
            letter-spacing: 0.01em;
        }
        .badge-active {
            background: #d4edda;
            color: #155724;
        }
        .badge-inactive {
            background: #f8d7da;
            color: #721c24;
        }
        .badge-pending {
            background: #fff3cd;
            color: #856404;
        }
        [data-bs-theme="dark"] .badge-active {
            background: #1a3a2a;
            color: #7ddf90;
        }
        [data-bs-theme="dark"] .badge-inactive {
            background: #3a1a1a;
            color: #f5a0a0;
        }
        [data-bs-theme="dark"] .badge-pending {
            background: #3a3520;
            color: #f5d77d;
        }

        /* Skeleton loader */
        .skeleton {
            background: linear-gradient(90deg,
                    var(--app-border) 25%,
                    rgba(var(--app-accent-rgb), 0.15) 50%,
                    var(--app-border) 75%);
            background-size: 200% 100%;
            animation: shimmer 1.5s infinite;
            border-radius: var(--app-radius);
            height: 16px;
            margin: 6px 0;
        }
        .skeleton.dissolve {
            animation: dissolveOut 0.5s ease forwards;
        }
        @keyframes shimmer {
            0% {
                background-position: 200% 0;
            }
            100% {
                background-position: -200% 0;
            }
        }
        @keyframes dissolveOut {
            to {
                opacity: 0;
                transform: scale(0.97);
            }
        }

        /* Table staggered rows */
        .table-row-staggered {
            opacity: 0;
            animation: rowFadeIn 0.4s ease forwards;
        }
        .table-row-staggered:nth-child(1) {
            animation-delay: 0.03s;
        }
        .table-row-staggered:nth-child(2) {
            animation-delay: 0.06s;
        }
        .table-row-staggered:nth-child(3) {
            animation-delay: 0.09s;
        }
        .table-row-staggered:nth-child(4) {
            animation-delay: 0.12s;
        }
        .table-row-staggered:nth-child(5) {
            animation-delay: 0.15s;
        }
        @keyframes rowFadeIn {
            from {
                opacity: 0;
                transform: translateY(6px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* Table sort glow */
        .sort-active {
            border-bottom: 3px solid var(--app-accent);
            box-shadow: 0 2px 8px rgba(var(--app-accent-rgb), 0.2);
        }

        /* Row expansion preview */
        .table-row-expand {
            transition: all 0.3s ease;
        }
        .table-row-expand:hover {
            background: rgba(var(--app-accent-rgb), 0.04);
        }
        .row-preview {
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.35s ease, padding 0.35s ease;
            font-size: 0.82rem;
            color: var(--app-text-secondary);
            padding: 0 1rem;
        }
        .table-row-expand:hover .row-preview {
            max-height: 50px;
            padding: 0.3rem 1rem 0.6rem;
        }

        /* Toast */
        .toast-custom {
            position: fixed;
            bottom: 20px;
            right: 20px;
            z-index: 9990;
            background: var(--app-surface);
            border: 1px solid var(--app-border);
            border-radius: var(--app-radius);
            box-shadow: var(--app-shadow-lg);
            padding: 0.9rem 1.3rem;
            animation: toastSlideIn 0.4s ease;
            display: flex;
            align-items: center;
            gap: 10px;
            max-width: 380px;
        }
        @keyframes toastSlideIn {
            from {
                opacity: 0;
                transform: translateY(30px) scale(0.9);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        /* Back to top */
        #backToTop {
            position: fixed;
            bottom: 24px;
            left: 24px;
            z-index: 9980;
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background: var(--app-accent);
            color: #fff;
            border: none;
            cursor: pointer;
            opacity: 0;
            transform: translateY(20px);
            transition: all 0.35s ease;
            box-shadow: var(--app-shadow-md);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.1rem;
        }
        #backToTop.visible {
            opacity: 1;
            transform: translateY(0);
        }
        #backToTop:hover {
            transform: translateY(-3px);
            box-shadow: var(--app-shadow-lg);
        }

        /* FAB */
        #fabButton {
            position: fixed;
            bottom: 24px;
            right: 24px;
            z-index: 9980;
            width: 52px;
            height: 52px;
            border-radius: 50%;
            background: var(--app-accent);
            color: #fff;
            border: none;
            cursor: pointer;
            box-shadow: var(--app-shadow-lg);
            font-size: 1.3rem;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        #fabButton:hover {
            transform: scale(1.08);
            box-shadow: 0 8px 28px rgba(var(--app-accent-rgb), 0.4);
        }
        #fabButton:active {
            transform: scale(0.94);
        }

        /* Modal glass */
        .modal-content {
            border-radius: var(--app-radius);
            border: 1px solid var(--app-border);
            box-shadow: var(--app-shadow-lg);
            background: rgba(var(--app-surface-rgb), 0.92);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            animation: modalUnfold 0.35s ease;
        }
        @keyframes modalUnfold {
            from {
                opacity: 0;
                transform: scale(0.94);
                filter: blur(4px);
            }
            to {
                opacity: 1;
                transform: scale(1);
                filter: blur(0);
            }
        }

        /* Tabs */
        .app-tabs {
            display: flex;
            gap: 0;
            border-bottom: 1px solid var(--app-border);
            position: relative;
            margin-bottom: 1rem;
        }
        .app-tab {
            padding: 0.55rem 1.1rem;
            cursor: pointer;
            color: var(--app-text-secondary);
            border-radius: var(--app-radius) var(--app-radius) 0 0;
            transition: all 0.2s ease;
            position: relative;
            white-space: nowrap;
            font-size: 0.9rem;
        }
        .app-tab:hover {
            color: var(--app-text);
            background: rgba(var(--app-accent-rgb), 0.04);
        }
        .app-tab.active {
            color: var(--app-accent);
            font-weight: 600;
        }
        .app-tab .tab-close {
            margin-left: 6px;
            opacity: 0;
            transition: opacity 0.2s;
            cursor: pointer;
            font-size: 0.7rem;
            vertical-align: middle;
        }
        .app-tab:hover .tab-close {
            opacity: 0.7;
        }
        .app-tab.closing {
            animation: tabClose 0.3s ease forwards;
        }
        @keyframes tabClose {
            to {
                opacity: 0;
                transform: translateX(20px) scale(0.8);
                max-width: 0;
                padding: 0;
                margin: 0;
            }
        }
        .tab-indicator {
            position: absolute;
            bottom: -1px;
            height: 3px;
            background: var(--app-accent);
            border-radius: 3px 3px 0 0;
            transition: left 0.35s cubic-bezier(0.25, 0.8, 0.25, 1.2), width 0.35s ease;
        }

        /* Live pulse */
        .live-pulse {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #27ae60;
            display: inline-block;
            animation: pulseLive 1.8s infinite;
            margin-right: 4px;
        }
        @keyframes pulseLive {
            0%,
            100% {
                box-shadow: 0 0 0 0 rgba(39, 174, 96, 0.6);
            }
            50% {
                box-shadow: 0 0 0 10px rgba(39, 174, 96, 0);
            }
        }

        /* Empty state */
        .empty-state {
            text-align: center;
            padding: 3rem 1rem;
        }
        .empty-state-icon {
            font-size: 4rem;
            color: var(--app-border);
            animation: floatBob 3s ease-in-out infinite;
            display: inline-block;
        }
        @keyframes floatBob {
            0%,
            100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-14px);
            }
        }

        /* Pull to refresh indicator */
        .ptr-indicator {
            text-align: center;
            padding: 0;
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease;
            color: var(--app-accent);
        }
        .ptr-indicator.show {
            max-height: 50px;
            padding: 10px;
        }

        /* Copy ripple */
        .copy-ripple {
            animation: copyPulse 0.5s ease-out;
        }
        @keyframes copyPulse {
            0% {
                box-shadow: 0 0 0 0 rgba(var(--app-accent-rgb), 0.7);
            }
            100% {
                box-shadow: 0 0 0 20px rgba(var(--app-accent-rgb), 0);
            }
        }

        /* Login blobs */
        .login-blobs {
            position: relative;
            overflow: hidden;
        }
        .blob {
            position: absolute;
            border-radius: 50%;
            opacity: 0.3;
            animation: blobFloat 12s ease-in-out infinite;
            pointer-events: none;
        }
        @keyframes blobFloat {
            0%,
            100% {
                transform: translate(0, 0) scale(1);
            }
            25% {
                transform: translate(40px, -30px) scale(1.15);
            }
            50% {
                transform: translate(-20px, 25px) scale(0.9);
            }
            75% {
                transform: translate(-35px, -15px) scale(1.1);
            }
        }

        /* Breadcrumb */
        .breadcrumb-item {
            animation: crumbSlide 0.4s ease-out;
        }
        @keyframes crumbSlide {
            from {
                opacity: 0;
                transform: translateX(-10px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        /* Animated counter */
        .counter-animated {
            transition: all 0.6s ease;
        }

        /* Print */
        @media print {
            .app-navbar,
            .app-sidebar,
            #fabButton,
            #backToTop,
            #topLoader,
            #cursorTrail,
            .toast-custom,
            .notification-bell {
                display: none !important;
            }
            body {
                background: #fff !important;
                color: #000 !important;
            }
            .main-content {
                margin-left: 0 !important;
            }
            .app-card {
                box-shadow: none !important;
                border: 1px solid #ccc !important;
            }
        }

        /* Theme transition overlay */
        #themeOverlay {
            position: fixed;
            pointer-events: none;
            z-index: 99999;
            border-radius: 50%;
            width: 0;
            height: 0;
            background: var(--app-bg);
            transition: none;
            transform: translate(-50%, -50%);
        }
        #themeOverlay.animating {
            animation: themeWipe 0.45s ease forwards;
        }
        @keyframes themeWipe {
            to {
                width: 400vmax;
                height: 400vmax;
            }
        }
    </style>
</head>
<body>

    <!-- Cursor Trail -->
    <div id="cursorTrail"></div>
    <!-- Ambient Light -->
    <div id="ambientLight"></div>
    <!-- Top Loader -->
    <div id="topLoader"></div>
    <!-- Theme Overlay -->
    <div id="themeOverlay"></div>

    <!-- Toast Container -->
    <div id="toastContainer"></div>

    <!-- Navbar -->
    <nav class="app-navbar" id="appNavbar">
        <div class="d-flex align-items-center justify-content-between">
            <div class="d-flex align-items-center gap-3">
                <button class="btn btn-sm d-md-none" id="mobileMenuBtn" style="background:none;border:none;color:var(--app-text);font-size:1.3rem;">
                    <i class="fa-solid fa-bars"></i>
                </button>
                <a href="#" class="navbar-brand d-flex align-items-center gap-2 text-decoration-none" style="color:var(--app-text);font-weight:700;">
                    <span class="navbar-brand-icon"><i class="fa-solid fa-cubes" style="color:var(--app-accent);"></i></span>
                    <span id="navbarAppName">UnifiedApp</span>
                </a>
            </div>
            <div class="d-flex align-items-center gap-3">
                <!-- Quick Search -->
                <div class="d-none d-md-block">
                    <input type="text" class="form-control form-control-sm search-input" placeholder="Quick search..." style="width:200px;border-radius:var(--app-radius);background:var(--app-surface);color:var(--app-text);border:2px solid var(--app-border);transition:all 0.3s ease;">
                </div>
                <!-- Notification Bell -->
                <span class="notification-bell" id="notifBell" title="Notifications">
                    <i class="fa-solid fa-bell" style="font-size:1.2rem;color:var(--app-text-secondary);"></i>
                    <span class="badge rounded-pill bg-danger" id="notifBadge" style="position:absolute;top:-6px;right:-10px;font-size:0.6rem;display:none;">3</span>
                </span>
                <!-- Theme Toggle -->
                <button class="btn btn-sm" id="themeToggle" style="background:none;border:none;color:var(--app-text);font-size:1.2rem;transition:transform 0.4s ease;" title="Toggle theme">
                    <i class="fa-solid fa-moon" id="themeIcon"></i>
                </button>
                <!-- User Avatar -->
                <div style="width:34px;height:34px;border-radius:50%;background:var(--app-accent);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:0.8rem;cursor:pointer;" title="User: Admin">
                    AD
                </div>
            </div>
        </div>
    </nav>

    <!-- Sidebar -->
    <aside class="app-sidebar" id="appSidebar">
        <nav class="d-flex flex-column">
            <a href="#" class="sidebar-item active"><i class="fa-solid fa-gauge"></i> Dashboard</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-table"></i> Data Table</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-file-import"></i> Import</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-file-export"></i> Export</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-trash-can"></i> Trash <span class="badge rounded-pill bg-secondary ms-auto" id="trashBadge" style="font-size:0.65rem;">5</span></a>
            <hr style="border-color:var(--app-border);margin:0.3rem 1rem;">
            <a href="#" class="sidebar-item"><i class="fa-solid fa-users"></i> Users</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-gear"></i> Settings</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-heart-pulse"></i> Health</a>
            <a href="#" class="sidebar-item"><i class="fa-solid fa-list-check"></i> Audit Log</a>
        </nav>
    </aside>

    <!-- Main Content -->
    <div class="main-content content-entrance" id="mainContent">
        <!-- Breadcrumb -->
        <nav aria-label="breadcrumb" class="mb-3">
            <ol class="breadcrumb">
                <li class="breadcrumb-item"><a href="#" style="color:var(--app-accent);">Home</a></li>
                <li class="breadcrumb-item active" style="color:var(--app-text-secondary);">Visual Demo</li>
            </ol>
        </nav>

        <h1 class="mb-3" style="font-weight:700;">๐จ Visual Features Demo</h1>
        <p class="text-muted mb-4">All micro-interactions, animations, and unified UI elements in one page.</p>

        <!-- Dashboard Stats Cards -->
        <div class="row g-3 mb-4">
            <div class="col-md-3 col-6">
                <div class="app-card tilt-card text-center">
                    <div class="card-bg-pattern"></div>
                    <div style="position:relative;z-index:1;">
                        <div class="live-pulse" style="margin-bottom:4px;"></div>
                        <h3 class="counter-animated" id="counterTotal" style="font-weight:800;">0</h3>
                        <small style="color:var(--app-text-secondary);">Total Records</small>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="app-card tilt-card text-center">
                    <div class="card-bg-pattern"></div>
                    <div style="position:relative;z-index:1;">
                        <h3 class="counter-animated" id="counterActive" style="font-weight:800;">0</h3>
                        <small style="color:var(--app-text-secondary);">Active</small>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="app-card tilt-card text-center">
                    <div class="card-bg-pattern"></div>
                    <div style="position:relative;z-index:1;">
                        <h3 class="counter-animated" id="counterExports" style="font-weight:800;">0</h3>
                        <small style="color:var(--app-text-secondary);">Exports Today</small>
                    </div>
                </div>
            </div>
            <div class="col-md-3 col-6">
                <div class="app-card tilt-card text-center">
                    <div class="card-bg-pattern"></div>
                    <div style="position:relative;z-index:1;">
                        <h3 class="counter-animated" id="counterHealth" style="font-weight:800;">0</h3>
                        <small style="color:var(--app-text-secondary);">Health Score</small>
                    </div>
                </div>
            </div>
        </div>

        <!-- Tabs -->
        <div class="app-tabs" id="appTabs">
            <div class="app-tab active" data-tab="tab1">๐“ Overview</div>
            <div class="app-tab" data-tab="tab2">๐“ Data Table</div>
            <div class="app-tab" data-tab="tab3">๐“ Forms</div>
            <div class="app-tab" data-tab="tab4">๐”” Notifications</div>
            <div class="tab-indicator" id="tabIndicator"></div>
        </div>

        <!-- Tab Content: Overview -->
        <div class="tab-content active" id="tab1">
            <div class="row g-3">
                <div class="col-lg-6">
                    <div class="app-card">
                        <h5 style="font-weight:600;">๐“ Status Distribution</h5>
                        <canvas id="chartStatus" height="200"></canvas>
                    </div>
                </div>
                <div class="col-lg-6">
                    <div class="app-card">
                        <h5 style="font-weight:600;">๐ท๏ธ Status Badges</h5>
                        <div class="d-flex gap-2 flex-wrap mt-3">
                            <span class="badge-status badge-active">Active</span>
                            <span class="badge-status badge-inactive">Inactive</span>
                            <span class="badge-status badge-pending">Pending</span>
                            <span class="badge-status" style="background:#e8e0f0;color:#5b3e9e;">Review</span>
                            <span class="badge-status" style="background:#d5e8f5;color:#1a5c8a;">Draft</span>
                        </div>
                        <hr style="border-color:var(--app-border);">
                        <h6>๐ข Live Indicator</h6>
                        <p style="color:var(--app-text-secondary);">
                            <span class="live-pulse"></span> Data refreshed just now โ€” auto-updates every 60s.
                        </p>
                    </div>
                </div>
            </div>
            <!-- Empty State -->
            <div class="app-card mt-3">
                <div class="empty-state">
                    <div class="empty-state-icon">๐“ญ</div>
                    <h5 style="color:var(--app-text-secondary);">No items here yet</h5>
                    <p style="color:var(--app-text-secondary);">This is what an empty state looks like โ€” with a gentle floating animation.</p>
                </div>
            </div>
        </div>

        <!-- Tab Content: Data Table -->
        <div class="tab-content" id="tab2" style="display:none;">
            <div class="app-card">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h5 style="font-weight:600;">๐“ Dynamic Data Table</h5>
                    <div class="d-flex gap-2">
                        <button class="btn btn-sm" style="border:1px solid var(--app-border);color:var(--app-text);" id="btnBulkEdit" disabled>Bulk Edit</button>
                        <button class="btn btn-sm" style="background:var(--app-accent);color:#fff;">Export</button>
                    </div>
                </div>
                <!-- Skeleton Loader (hidden by default) -->
                <div id="skeletonLoader" style="display:none;">
                    <div class="skeleton" style="width:100%;"></div>
                    <div class="skeleton" style="width:85%;"></div>
                    <div class="skeleton" style="width:70%;"></div>
                    <div class="skeleton" style="width:90%;"></div>
                    <div class="skeleton" style="width:60%;"></div>
                </div>
                <div style="overflow-x:auto;">
                    <table class="table" style="color:var(--app-text);border-color:var(--app-border);">
                        <thead>
                            <tr>
                                <th><input type="checkbox" id="selectAll"></th>
                                <th class="sort-active">Title <i class="fa-solid fa-sort-up" style="font-size:0.7rem;"></i></th>
                                <th>Status</th>
                                <th>Category</th>
                                <th>Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody id="tableBody">
                        </tbody>
                    </table>
                </div>
                <small style="color:var(--app-text-secondary);">๐’ก Hover over rows to see expansion preview. Right-click for context menu. Staggered fade-in on load.</small>
            </div>
        </div>

        <!-- Tab Content: Forms -->
        <div class="tab-content" id="tab3" style="display:none;">
            <div class="app-card" style="max-width:500px;">
                <h5 style="font-weight:600;">๐“ Form with Floating Labels</h5>
                <div class="form-floating-custom">
                    <input type="text" id="demoInput1" placeholder=" ">
                    <label for="demoInput1">Full Name</label>
                </div>
                <div class="form-floating-custom">
                    <input type="email" id="demoInput2" placeholder=" " maxlength="40">
                    <label for="demoInput2">Email Address</label>
                    <div class="char-countdown" id="charCount">40 chars remaining</div>
                </div>
                <div class="form-floating-custom" id="errorField">
                    <input type="text" id="demoInput3" placeholder=" ">
                    <label for="demoInput3">Required Field</label>
                </div>
                <div class="d-flex gap-3 align-items-center mt-3 mb-3">
                    <label class="custom-check">
                        <input type="checkbox" checked>
                        <span class="checkmark"></span> Accept terms
                    </label>
                    <label class="custom-check">
                        <input type="checkbox">
                        <span class="checkmark"></span> Subscribe
                    </label>
                </div>
                <div class="d-flex gap-2">
                    <button class="btn" style="background:var(--app-accent);color:#fff;" id="btnValidate"><span class="btn-icon">๐“ค</span> Submit</button>
                    <button class="btn" style="border:1px solid var(--app-border);color:var(--app-text);" disabled>Disabled Btn</button>
                    <button class="btn btn-sm" style="background:none;color:var(--app-text);" id="btnCopyTest" title="Copy to clipboard">๐“ Copy</button>
                </div>
                <small style="color:var(--app-text-secondary);display:block;margin-top:8px;">๐’ก Try submitting with empty required field to see shake + error. Watch character countdown. Click "Copy" for ripple.</small>
            </div>
        </div>

        <!-- Tab Content: Notifications -->
        <div class="tab-content" id="tab4" style="display:none;">
            <div class="app-card" style="max-width:500px;">
                <h5 style="font-weight:600;">๐”” Notification System</h5>
                <div class="d-flex gap-2 flex-wrap">
                    <button class="btn btn-sm" style="background:#27ae60;color:#fff;" onclick="showToast('success','โ… Operation completed successfully!')">Success Toast</button>
                    <button class="btn btn-sm" style="background:#e74c3c;color:#fff;" onclick="showToast('error','โ Something went wrong.')">Error Toast</button>
                    <button class="btn btn-sm" style="background:var(--app-accent);color:#fff;" onclick="triggerBell()">Ring Bell ๐””</button>
                    <button class="btn btn-sm" style="border:1px solid var(--app-border);color:var(--app-text);" onclick="triggerTopLoader()">Top Loader Bar</button>
                    <button class="btn btn-sm" style="border:1px solid var(--app-border);color:var(--app-text);" data-bs-toggle="modal" data-bs-target="#confirmModal">Confirmation Modal</button>
                </div>
                <hr style="border-color:var(--app-border);">
                <button class="btn btn-sm" style="border:1px solid var(--app-border);color:var(--app-text);" id="btnShowSkeleton">Show Skeleton โ’ Dissolve</button>
                <div id="skeletonDemo" style="margin-top:8px;"></div>
            </div>
        </div>

        <!-- Pull to Refresh Indicator -->
        <div class="ptr-indicator" id="ptrIndicator">
            <i class="fa-solid fa-cubes" style="font-size:1.5rem;"></i> Pull to refresh...
        </div>
    </div>

    <!-- FAB -->
    <button id="fabButton" title="New Record">๏ผ</button>
    <!-- Back to Top -->
    <button id="backToTop" title="Back to top">โ‘</button>

    <!-- Confirmation Modal -->
    <div class="modal fade" id="confirmModal" tabindex="-1">
        <div class="modal-dialog modal-dialog-centered">
            <div class="modal-content" style="background:rgba(var(--app-surface-rgb),0.9);">
                <div class="modal-header" style="border-color:var(--app-border);">
                    <h5 class="modal-title" style="color:var(--app-text);">โ ๏ธ Confirm Action</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" style="filter:invert(var(--bs-invert,0));"></button>
                </div>
                <div class="modal-body" style="color:var(--app-text);">
                    Are you sure you want to proceed? This demonstrates the glassmorphism modal with card-unfold animation.
                </div>
                <div class="modal-footer" style="border-color:var(--app-border);">
                    <button class="btn btn-sm" style="border:1px solid var(--app-border);color:var(--app-text);" data-bs-dismiss="modal">Cancel</button>
                    <button class="btn btn-sm" style="background:#e74c3c;color:#fff;" data-bs-dismiss="modal">Delete</button>
                </div>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">
    </script>

    <script>
        (function() {
            // ==================== THEME ====================
            const htmlRoot = document.getElementById('htmlRoot');
            const themeIcon = document.getElementById('themeIcon');
            const themeToggle = document.getElementById('themeToggle');
            const themeOverlay = document.getElementById('themeOverlay');
            const cursorTrail = document.getElementById('cursorTrail');

            function getStoredTheme() { return localStorage.getItem('app-theme'); }

            function setTheme(theme) {
                htmlRoot.setAttribute('data-bs-theme', theme);
                localStorage.setItem('app-theme', theme);
                themeIcon.className = theme === 'dark' ? 'fa-solid fa-sun' : 'fa-solid fa-moon';
                document.documentElement.style.setProperty('--app-cursor-trail', theme === 'dark' ? 'block' :
                    'none');
                cursorTrail.style.display = theme === 'dark' ? 'block' : 'none';
            }

            function toggleTheme(e) {
                const rect = themeToggle.getBoundingClientRect();
                const cx = rect.left + rect.width / 2;
                const cy = rect.top + rect.height / 2;
                themeOverlay.style.left = cx + 'px';
                themeOverlay.style.top = cy + 'px';
                themeOverlay.style.width = '0px';
                themeOverlay.style.height = '0px';
                themeOverlay.style.background = htmlRoot.getAttribute('data-bs-theme') === 'dark' ?
                    '#FAF9F6' : '#1E1E2E';
                themeOverlay.classList.add('animating');
                const newTheme = htmlRoot.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
                setTimeout(() => {
                    setTheme(newTheme);
                    themeOverlay.classList.remove('animating');
                    themeOverlay.style.width = '0px';
                    themeOverlay.style.height = '0px';
                }, 200);
            }

            // Init theme
            const stored = getStoredTheme();
            const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
            const initTheme = stored || (prefersDark ? 'dark' : 'light');
            setTheme(initTheme);
            themeToggle.addEventListener('click', toggleTheme);

            // Scheduled theme (demo: toggle based on time)
            function checkScheduledTheme() {
                const hour = new Date().getHours();
                const autoTheme = (hour >= 6 && hour < 18) ? 'light' : 'dark';
                if (!stored) setTheme(autoTheme);
            }
            checkScheduledTheme();

            // ==================== CURSOR TRAIL ====================
            document.addEventListener('mousemove', function(e) {
                cursorTrail.style.left = e.clientX + 'px';
                cursorTrail.style.top = e.clientY + 'px';
            });

            // ==================== NAVBAR SCROLL FROSTED GLASS ====================
            const navbar = document.getElementById('appNavbar');
            window.addEventListener('scroll', function() {
                if (window.scrollY > 30) {
                    navbar.classList.add('scrolled');
                } else {
                    navbar.classList.remove('scrolled');
                }
                // Back to top button
                const btt = document.getElementById('backToTop');
                if (window.scrollY > 400) {
                    btt.classList.add('visible');
                } else {
                    btt.classList.remove('visible');
                }
            });

            // ==================== BACK TO TOP ====================
            document.getElementById('backToTop').addEventListener('click', function() {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            });

            // ==================== SIDEBAR MOBILE ====================
            const sidebar = document.getElementById('appSidebar');
            document.getElementById('mobileMenuBtn').addEventListener('click', function() {
                sidebar.classList.toggle('mobile-open');
            });
            document.addEventListener('click', function(e) {
                if (!sidebar.contains(e.target) && e.target.id !== 'mobileMenuBtn' && window.innerWidth <=
                    768) {
                    sidebar.classList.remove('mobile-open');
                }
            });

            // ==================== NOTIFICATION BELL ====================
            const notifBell = document.getElementById('notifBell');
            const notifBadge = document.getElementById('notifBadge');
            notifBadge.style.display = 'block';
            notifBadge.textContent = '3';

            function triggerBell() {
                notifBell.classList.add('swing');
                const count = parseInt(notifBadge.textContent) + 1;
                notifBadge.textContent = count;
                notifBadge.classList.add('badge-pop');
                setTimeout(() => {
                    notifBell.classList.remove('swing');
                    notifBadge.classList.remove('badge-pop');
                }, 700);
            }
            notifBell.addEventListener('click', function() {
                alert('๐”” Notification dropdown would appear here.\nRecent audit events for your user.');
                notifBadge.textContent = '0';
                notifBadge.style.display = 'none';
            });

            // ==================== TOAST ====================
            function showToast(type, message) {
                const container = document.getElementById('toastContainer');
                const toast = document.createElement('div');
                toast.className = 'toast-custom';
                toast.innerHTML =
                    `<span>${type==='success'?'โ…':'โ'}</span> <span style="color:var(--app-text);">${message}</span>`;
                container.appendChild(toast);
                setTimeout(() => {
                    toast.style.opacity = '0';
                    toast.style.transform = 'translateY(20px)';
                    setTimeout(() => toast.remove(), 400);
                }, 2800);
            }
            window.showToast = showToast;

            // ==================== TOP LOADER ====================
            function triggerTopLoader() {
                const loader = document.getElementById('topLoader');
                loader.classList.add('active');
                loader.style.display = 'block';
                loader.style.width = '0%';
                loader.style.opacity = '1';
                setTimeout(() => { loader.style.width = '70%'; }, 100);
                setTimeout(() => {
                    loader.classList.add('done');
                    setTimeout(() => {
                        loader.classList.remove('active', 'done');
                        loader.style.display = 'none';
                        loader.style.width = '0%';
                    }, 400);
                }, 1200);
            }
            window.triggerTopLoader = triggerTopLoader;

            // ==================== SKELETON + DISSOLVE ====================
            document.getElementById('btnShowSkeleton').addEventListener('click', function() {
                const container = document.getElementById('skeletonDemo');
                container.innerHTML = `
                <div class="skeleton" style="width:100%;"></div>
                <div class="skeleton" style="width:80%;"></div>
                <div class="skeleton" style="width:60%;"></div>
              `;
                setTimeout(() => {
                    const skels = container.querySelectorAll('.skeleton');
                    skels.forEach(s => s.classList.add('dissolve'));
                    setTimeout(() => { container.innerHTML =
                            '<p style="color:var(--app-accent);">โจ Content loaded!</p>'; }, 600);
                }, 1800);
            });

            // ==================== COUNTER ANIMATION ====================
            function animateCounter(id, target) {
                const el = document.getElementById(id);
                let current = 0;
                const step = Math.ceil(target / 60);
                const interval = setInterval(() => {
                    current += step;
                    if (current >= target) { current = target;
                        clearInterval(interval); }
                    el.textContent = current;
                }, 25);
            }
            animateCounter('counterTotal', 1427);
            animateCounter('counterActive', 892);
            animateCounter('counterExports', 34);
            animateCounter('counterHealth', 94);

            // ==================== CHART ====================
            const ctx = document.getElementById('chartStatus').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: ['Active', 'Inactive', 'Pending', 'Review'],
                    datasets: [{
                        data: [892, 210, 185, 140],
                        backgroundColor: ['#27ae60', '#e74c3c', '#f0a500', '#8e44ad'],
                        borderColor: 'transparent',
                        hoverBorderColor: 'var(--app-surface)',
                        hoverBorderWidth: 4,
                        hoverOffset: 12,
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            labels: { color: 'var(--app-text)', padding: 16, usePointStyle: true,
                                pointStyleWidth: 10 }
                        }
                    },
                    animation: { animateScale: true, animateRotate: true, duration: 1500 },
                }
            });

            // ==================== TABLE DATA ====================
            const tableData = [
                { title: 'Quarterly Report', status: 'Active', category: 'Finance', date: '2025-03-15' },
                { title: 'Server Maintenance', status: 'Pending', category: 'IT', date: '2025-04-01' },
                { title: 'Client Onboarding', status: 'Active', category: 'Sales', date: '2025-02-20' },
                { title: 'Policy Update', status: 'Inactive', category: 'HR', date: '2025-01-10' },
                { title: 'Annual Review', status: 'Pending', category: 'Management', date: '2025-05-05' },
            ];

            function getBadgeClass(status) {
                if (status === 'Active') return 'badge-active';
                if (status === 'Inactive') return 'badge-inactive';
                if (status === 'Pending') return 'badge-pending';
                return '';
            }

            function renderTable() {
                const tbody = document.getElementById('tableBody');
                tbody.innerHTML = '';
                tableData.forEach((row, i) => {
                    const tr = document.createElement('tr');
                    tr.className = 'table-row-staggered table-row-expand';
                    tr.style.borderColor = 'var(--app-border)';
                    tr.innerHTML = `
                <td><input type="checkbox" class="row-checkbox"></td>
                <td><strong>${row.title}</strong></td>
                <td><span class="badge-status ${getBadgeClass(row.status)}">${row.status}</span></td>
                <td>${row.category}</td>
                <td>${row.date}</td>
                <td>
                  <button class="btn btn-sm" style="background:none;border:none;color:var(--app-accent);" onclick="showToast('success','Copied: ${row.title}')" title="Copy">๐“</button>
                </td>
              `;
                    const preview = document.createElement('tr');
                    preview.className = 'table-row-expand';
                    preview.style.border = 'none';
                    preview.innerHTML =
                        `<td colspan="6"><div class="row-preview">๐“ Preview: ${row.title} โ€” Category: ${row.category} | Date: ${row.date}</div></td>`;
                    tbody.appendChild(tr);
                    tbody.appendChild(preview);
                });
            }
            renderTable();

            // Select all
            document.getElementById('selectAll').addEventListener('change', function() {
                const checkboxes = document.querySelectorAll('.row-checkbox');
                checkboxes.forEach(cb => cb.checked = this.checked);
                document.getElementById('btnBulkEdit').disabled = !this.checked;
            });
            document.getElementById('tableBody').addEventListener('change', function(e) {
                if (e.target.classList.contains('row-checkbox')) {
                    const anyChecked = document.querySelectorAll('.row-checkbox:checked').length > 0;
                    document.getElementById('btnBulkEdit').disabled = !anyChecked;
                }
            });

            // ==================== TABS ====================
            const tabButtons = document.querySelectorAll('.app-tab');
            const tabContents = document.querySelectorAll('.tab-content');
            const tabIndicator = document.getElementById('tabIndicator');

            function updateTabIndicator() {
                const activeTab = document.querySelector('.app-tab.active');
                if (activeTab) {
                    tabIndicator.style.left = activeTab.offsetLeft + 'px';
                    tabIndicator.style.width = activeTab.offsetWidth + 'px';
                }
            }
            updateTabIndicator();
            window.addEventListener('resize', updateTabIndicator);

            tabButtons.forEach(tab => {
                tab.addEventListener('click', function() {
                    tabButtons.forEach(t => t.classList.remove('active'));
                    this.classList.add('active');
                    updateTabIndicator();
                    const targetId = this.getAttribute('data-tab');
                    tabContents.forEach(tc => tc.style.display = 'none');
                    const target = document.getElementById(targetId);
                    if (target) {
                        target.style.display = 'block';
                        target.classList.add('content-entrance');
                    }
                    if (targetId === 'tab2') renderTable();
                });
            });

            // Tab close demo
            tabButtons.forEach(tab => {
                if (!tab.querySelector('.tab-close')) {
                    const closeSpan = document.createElement('span');
                    closeSpan.className = 'tab-close';
                    closeSpan.innerHTML = 'ร—';
                    closeSpan.addEventListener('click', function(e) {
                        e.stopPropagation();
                        tab.classList.add('closing');
                        setTimeout(() => {
                            tab.remove();
                            updateTabIndicator();
                            if (tab.classList.contains('active') && tabButtons.length > 0) {
                                tabButtons[0].click();
                            }
                        }, 300);
                    });
                    tab.appendChild(closeSpan);
                }
            });

            // ==================== FORM VALIDATION ====================
            document.getElementById('demoInput2').addEventListener('input', function() {
                const remaining = 40 - this.value.length;
                const countEl = document.getElementById('charCount');
                countEl.textContent = remaining + ' chars remaining';
                countEl.className = 'char-countdown';
                if (remaining < 15) countEl.classList.add('warning');
                if (remaining < 5) countEl.classList.add('danger');
            });

            // Auto float labels
            document.querySelectorAll('.form-floating-custom input, .form-floating-custom textarea').forEach(
            input => {
                input.addEventListener('input', function() {
                    if (this.value) this.classList.add('filled');
                    else this.classList.remove('filled');
                });
                input.addEventListener('blur', function() {
                    if (this.value) this.classList.add('filled');
                    else this.classList.remove('filled');
                });
            });

            document.getElementById('btnValidate').addEventListener('click', function() {
                const field = document.getElementById('errorField');
                const input = document.getElementById('demoInput3');
                if (!input.value.trim()) {
                    field.classList.add('error');
                    setTimeout(() => field.classList.remove('error'), 500);
                    showToast('error', 'Please fill in the required field.');
                } else {
                    showToast('success', 'Form submitted successfully!');
                }
            });

            // Copy button
            document.getElementById('btnCopyTest').addEventListener('click', function() {
                this.classList.add('copy-ripple');
                showToast('success', 'Copied to clipboard!');
                setTimeout(() => this.classList.remove('copy-ripple'), 600);
            });

            // ==================== PULL TO REFRESH (mobile) ====================
            let touchStartY = 0;
            const ptrIndicator = document.getElementById('ptrIndicator');
            document.addEventListener('touchstart', function(e) { touchStartY = e.touches[0].clientY; }, {
                passive: true });
            document.addEventListener('touchmove', function(e) {
                if (window.scrollY < 5 && e.touches[0].clientY - touchStartY > 60) {
                    ptrIndicator.classList.add('show');
                }
            }, { passive: true });
            document.addEventListener('touchend', function() {
                if (ptrIndicator.classList.contains('show')) {
                    setTimeout(() => {
                        ptrIndicator.classList.remove('show');
                        showToast('success', 'Page refreshed!');
                        renderTable();
                    }, 600);
                }
            });

            // ==================== FAB ====================
            document.getElementById('fabButton').addEventListener('click', function() {
                showToast('success', 'Opening new record form...');
                document.querySelector('.app-tab[data-tab="tab3"]').click();
                document.getElementById('demoInput1').focus();
            });

            // ==================== RIGHT CLICK CONTEXT MENU (desktop) ====================
            document.addEventListener('contextmenu', function(e) {
                const row = e.target.closest('.table-row-expand');
                if (row) {
                    e.preventDefault();
                    const title = row.querySelector('strong')?.textContent || 'row';
                    alert(
                        `๐–ฑ๏ธ Context Menu for: "${title}"\n\nโ€ข Edit\nโ€ข Delete\nโ€ข Export Single\nโ€ข Copy\nโ€ข Duplicate\n\n(This would be a custom dropdown in the real app.)`
                        );
                }
            });

            // ==================== LONG PRESS TOOLTIP (mobile) ====================
            let longPressTimer;
            document.addEventListener('touchstart', function(e) {
                const row = e.target.closest('.table-row-expand');
                if (row && window.innerWidth <= 768) {
                    longPressTimer = setTimeout(() => {
                        showToast('success', '๐’ก Tap to edit, hold for menu');
                    }, 600);
                }
            }, { passive: true });
            document.addEventListener('touchend', function() { clearTimeout(longPressTimer); });
            document.addEventListener('touchmove', function() { clearTimeout(longPressTimer); });

            // ==================== KEYBOARD ACCESSIBILITY ====================
            document.addEventListener('keydown', function(e) {
                if (e.key === 'Escape') {
                    document.querySelectorAll('.toast-custom').forEach(t => t.remove());
                    sidebar.classList.remove('mobile-open');
                }
            });

            // ==================== INIT ====================
            console.log('โ… UnifiedApp Visual Demo loaded.');
            console.log('๐จ Features active: theme toggle, ripple, skeleton, counters, chart, tabs, modals, toasts, navbar blur, breadcrumbs, FAB, back-to-top, notifications, form validation, pull-to-refresh, cursor trail, grain texture, and more.');
            console.log('๐’ก Try: scrolling, hovering cards, clicking buttons, switching theme, ringing bell, toggling tabs.');

            // Trigger bell on load as demo
            setTimeout(triggerBell, 3000);

            // Expose for HTML onclick
            window.triggerBell = triggerBell;
            window.triggerTopLoader = triggerTopLoader;
            window.showToast = showToast;
        })();
    </script>
</body>
</html>
```
