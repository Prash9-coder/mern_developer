#!/usr/bin/env python3
"""
Advanced Styling, Animations, and Modern UI Component Agent
Provides sophisticated CSS animations, modern styling, and component generation
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
import re

class AdvancedStylingAgent:
    """
    Advanced Styling, Animations, and Modern UI Component Agent
    
    Features:
    - Modern CSS animations and transitions
    - Advanced component library generation
    - Responsive design systems
    - Interactive UI elements
    - Performance-optimized styling
    - Accessibility-compliant design
    - Theme generation and customization
    - Micro-interactions and hover effects
    - Loading animations and skeleton screens
    - Glassmorphism and modern design trends
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.animation_library = self._initialize_animation_library()
        self.component_templates = self._initialize_component_templates()
        self.design_systems = self._initialize_design_systems()
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
    
    def _initialize_animation_library(self) -> Dict:
        """Initialize comprehensive animation library"""
        return {
            # Entry Animations
            'fade_in': {
                'css': """
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
.fade-in {
    animation: fadeIn 0.6s ease-out forwards;
}
""",
                'tailwind': 'animate-fade-in',
                'description': 'Smooth fade-in animation'
            },
            
            'slide_in_up': {
                'css': """
@keyframes slideInUp {
    from { 
        opacity: 0;
        transform: translateY(30px);
    }
    to { 
        opacity: 1;
        transform: translateY(0);
    }
}
.slide-in-up {
    animation: slideInUp 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
}
""",
                'tailwind': 'animate-slide-in-up',
                'description': 'Slide in from bottom'
            },
            
            'slide_in_down': {
                'css': """
@keyframes slideInDown {
    from { 
        opacity: 0;
        transform: translateY(-30px);
    }
    to { 
        opacity: 1;
        transform: translateY(0);
    }
}
.slide-in-down {
    animation: slideInDown 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
}
""",
                'tailwind': 'animate-slide-in-down',
                'description': 'Slide in from top'
            },
            
            'slide_in_left': {
                'css': """
@keyframes slideInLeft {
    from { 
        opacity: 0;
        transform: translateX(-30px);
    }
    to { 
        opacity: 1;
        transform: translateX(0);
    }
}
.slide-in-left {
    animation: slideInLeft 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
}
""",
                'tailwind': 'animate-slide-in-left',
                'description': 'Slide in from left'
            },
            
            'slide_in_right': {
                'css': """
@keyframes slideInRight {
    from { 
        opacity: 0;
        transform: translateX(30px);
    }
    to { 
        opacity: 1;
        transform: translateX(0);
    }
}
.slide-in-right {
    animation: slideInRight 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
}
""",
                'tailwind': 'animate-slide-in-right',
                'description': 'Slide in from right'
            },
            
            'zoom_in': {
                'css': """
@keyframes zoomIn {
    from { 
        opacity: 0;
        transform: scale(0.8);
    }
    to { 
        opacity: 1;
        transform: scale(1);
    }
}
.zoom-in {
    animation: zoomIn 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
}
""",
                'tailwind': 'animate-zoom-in',
                'description': 'Zoom in effect'
            },
            
            'bounce_in': {
                'css': """
@keyframes bounceIn {
    0% {
        opacity: 0;
        transform: scale(0.3) translate3d(0, 0, 0);
    }
    50% {
        opacity: 1;
        transform: scale(1.05) translate3d(0, 0, 0);
    }
    70% {
        transform: scale(0.9) translate3d(0, 0, 0);
    }
    100% {
        opacity: 1;
        transform: scale(1) translate3d(0, 0, 0);
    }
}
.bounce-in {
    animation: bounceIn 1s ease-out forwards;
}
""",
                'tailwind': 'animate-bounce-in',
                'description': 'Bouncy entrance animation'
            },
            
            # Hover Animations
            'hover_lift': {
                'css': """
.hover-lift {
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.hover-lift:hover {
    transform: translateY(-8px);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
}
""",
                'tailwind': 'hover:-translate-y-2 hover:shadow-xl',
                'description': 'Lift effect on hover'
            },
            
            'hover_glow': {
                'css': """
.hover-glow {
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}
.hover-glow::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(45deg, transparent, rgba(255, 255, 255, 0.1), transparent);
    transform: translateX(-100%);
    transition: transform 0.6s ease;
}
.hover-glow:hover::before {
    transform: translateX(100%);
}
.hover-glow:hover {
    box-shadow: 0 0 20px rgba(59, 130, 246, 0.5);
}
""",
                'tailwind': 'hover:shadow-lg hover:shadow-blue-500/50',
                'description': 'Glowing effect on hover'
            },
            
            'hover_scale': {
                'css': """
.hover-scale {
    transition: transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.hover-scale:hover {
    transform: scale(1.05);
}
""",
                'tailwind': 'hover:scale-105',
                'description': 'Scale effect on hover'
            },
            
            'hover_rotate': {
                'css': """
.hover-rotate {
    transition: transform 0.3s ease;
}
.hover-rotate:hover {
    transform: rotate(5deg);
}
""",
                'tailwind': 'hover:rotate-1',
                'description': 'Rotation effect on hover'
            },
            
            # Loading Animations
            'spinner': {
                'css': """
@keyframes spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
.spinner {
    animation: spin 1s linear infinite;
    border: 3px solid #f3f3f3;
    border-top: 3px solid #3498db;
    border-radius: 50%;
    width: 30px;
    height: 30px;
}
""",
                'tailwind': 'animate-spin border-t-transparent',
                'description': 'Spinning loader animation'
            },
            
            'pulse': {
                'css': """
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}
.pulse {
    animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}
""",
                'tailwind': 'animate-pulse',
                'description': 'Pulsing effect'
            },
            
            'skeleton': {
                'css': """
@keyframes skeleton-loading {
    0% {
        background-position: -200px 0;
    }
    100% {
        background-position: calc(200px + 100%) 0;
    }
}
.skeleton {
    background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
    background-size: 200px 100%;
    animation: skeleton-loading 1.5s infinite;
}
""",
                'tailwind': 'bg-gray-200 animate-pulse',
                'description': 'Skeleton loading effect'
            },
            
            'progress_bar': {
                'css': """
@keyframes progress {
    0% { width: 0%; }
    100% { width: 100%; }
}
.progress-bar {
    background: linear-gradient(90deg, #4CAF50 0%, #45a049 100%);
    height: 4px;
    border-radius: 2px;
    animation: progress 2s ease-in-out;
}
""",
                'tailwind': 'bg-gradient-to-r from-green-400 to-green-600 h-1 rounded-full animate-pulse',
                'description': 'Progress bar animation'
            },
            
            # Micro-interactions
            'typing_indicator': {
                'css': """
@keyframes typing {
    from { width: 0; }
    to { width: 100%; }
}
@keyframes blink-caret {
    from, to { border-color: transparent; }
    50% { border-color: #3B82F6; }
}
.typing-indicator {
    overflow: hidden;
    border-right: 2px solid #3B82F6;
    white-space: nowrap;
    margin: 0 auto;
    animation: 
        typing 3.5s steps(40, end),
        blink-caret 0.75s step-end infinite;
}
""",
                'tailwind': 'animate-typing',
                'description': 'Typing animation effect'
            },
            
            'floating': {
                'css': """
@keyframes floating {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
    100% { transform: translateY(0px); }
}
.floating {
    animation: floating 3s ease-in-out infinite;
}
""",
                'tailwind': 'animate-float',
                'description': 'Floating animation'
            },
            
            # Advanced Effects
            'glassmorphism': {
                'css': """
.glassmorphism {
    background: rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
}
.glassmorphism-dark {
    background: rgba(0, 0, 0, 0.25);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}
""",
                'tailwind': 'bg-white/25 backdrop-blur-md border border-white/18 shadow-xl',
                'description': 'Glassmorphism effect'
            },
            
            'neumorphism': {
                'css': """
.neumorphism {
    background: #e0e0e0;
    box-shadow: 9px 9px 18px #bebebe, -9px -9px 18px #ffffff;
    border-radius: 15px;
}
.neumorphism-dark {
    background: #2a2a2a;
    box-shadow: 9px 9px 18px #1f1f1f, -9px -9px 18px #353535;
    border-radius: 15px;
}
""",
                'tailwind': 'bg-gray-300 shadow-inner shadow-white/50',
                'description': 'Neumorphism effect'
            },
            
            'shimmer': {
                'css': """
@keyframes shimmer {
    0% { background-position: -200px 0; }
    100% { background-position: calc(200px + 100%) 0; }
}
.shimmer {
    background: linear-gradient(
        90deg,
        #f0f0f0 0px,
        #e0e0e0 40px,
        #f0f0f0 80px
    );
    background-size: 200px;
    animation: shimmer 1.5s infinite;
}
""",
                'tailwind': 'bg-gradient-to-r from-gray-200 via-gray-300 to-gray-200 bg-[length:200px_100%] animate-pulse',
                'description': 'Shimmer loading effect'
            }
        }
    
    def _initialize_component_templates(self) -> Dict:
        """Initialize component templates for modern UI elements"""
        return {
            'modern_button': {
                'css': """
/* Modern Button Styles */
.modern-button {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 12px 24px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.modern-button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
    transition: left 0.5s;
}

.modern-button:hover::before {
    left: 100%;
}

.modern-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
}

.modern-button:active {
    transform: translateY(0);
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

/* Button Variants */
.modern-button--primary {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.modern-button--secondary {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.modern-button--success {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.modern-button--danger {
    background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
}

/* Button Sizes */
.modern-button--small {
    padding: 8px 16px;
    font-size: 12px;
}

.modern-button--large {
    padding: 16px 32px;
    font-size: 16px;
}

/* Icon Button */
.modern-button--icon {
    width: 48px;
    height: 48px;
    padding: 0;
    border-radius: 50%;
}
""",
                'jsx': """
import React from 'react';

const ModernButton = ({ 
    children, 
    variant = 'primary', 
    size = 'medium', 
    icon, 
    disabled = false, 
    onClick,
    className = '',
    ...props 
}) => {
    const buttonClasses = [
        'modern-button',
        `modern-button--${variant}`,
        `modern-button--${size}`,
        className
    ].join(' ');

    return (
        <button
            className={buttonClasses}
            disabled={disabled}
            onClick={onClick}
            {...props}
        >
            {icon && <span className="mr-2">{icon}</span>}
            {children}
        </button>
    );
};

export default ModernButton;
""",
                'description': 'Modern animated button with variants and effects'
            },
            
            'glass_card': {
                'css': """
/* Glass Card Component */
.glass-card {
    position: relative;
    background: rgba(255, 255, 255, 0.25);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    transition: all 0.3s ease;
}

.glass-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0));
    border-radius: 16px;
    pointer-events: none;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 35px rgba(31, 38, 135, 0.4);
}

.glass-card--dark {
    background: rgba(0, 0, 0, 0.25);
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}

/* Card Content */
.glass-card__header {
    margin-bottom: 16px;
}

.glass-card__title {
    font-size: 20px;
    font-weight: 700;
    color: #2d3748;
    margin-bottom: 8px;
}

.glass-card--dark .glass-card__title {
    color: #f7fafc;
}

.glass-card__content {
    color: #4a5568;
    line-height: 1.6;
}

.glass-card--dark .glass-card__content {
    color: #e2e8f0;
}
""",
                'jsx': """
import React from 'react';

const GlassCard = ({ 
    title, 
    children, 
    dark = false, 
    className = '',
    ...props 
}) => {
    const cardClasses = [
        'glass-card',
        dark ? 'glass-card--dark' : '',
        className
    ].join(' ');

    return (
        <div className={cardClasses} {...props}>
            {title && (
                <div className="glass-card__header">
                    <h3 className="glass-card__title">{title}</h3>
                </div>
            )}
            <div className="glass-card__content">
                {children}
            </div>
        </div>
    );
};

export default GlassCard;
""",
                'description': 'Glassmorphism card component with hover effects'
            },
            
            'animated_dropdown': {
                'css': """
/* Animated Dropdown */
.animated-dropdown {
    position: relative;
    display: inline-block;
}

.animated-dropdown__trigger {
    display: flex;
    align-items: center;
    padding: 8px 16px;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s ease;
}

.animated-dropdown__trigger:hover {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.animated-dropdown__menu {
    position: absolute;
    top: 100%;
    left: 0;
    min-width: 200px;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
    z-index: 1000;
    opacity: 0;
    visibility: hidden;
    transform: translateY(-10px);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.animated-dropdown.open .animated-dropdown__menu {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
}

.animated-dropdown__item {
    display: block;
    padding: 8px 16px;
    color: #4a5568;
    text-decoration: none;
    transition: background-color 0.2s ease;
}

.animated-dropdown__item:hover {
    background-color: #f7fafc;
}

.animated-dropdown__icon {
    margin-right: 8px;
}
""",
                'jsx': """
import React, { useState, useRef, useEffect } from 'react';

const AnimatedDropdown = ({ 
    trigger, 
    items = [], 
    position = 'bottom-left',
    className = '',
    ...props 
}) => {
    const [isOpen, setIsOpen] = useState(false);
    const dropdownRef = useRef(null);

    const positionClasses = {
        'bottom-left': 'top-full left-0',
        'bottom-right': 'top-full right-0',
        'top-left': 'bottom-full left-0',
        'top-right': 'bottom-full right-0'
    };

    useEffect(() => {
        const handleClickOutside = (event) => {
            if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
                setIsOpen(false);
            }
        };

        document.addEventListener('mousedown', handleClickOutside);
        return () => document.removeEventListener('mousedown', handleClickOutside);
    }, []);

    const dropdownClasses = [
        'animated-dropdown',
        isOpen ? 'open' : '',
        className
    ].join(' ');

    const menuClasses = [
        'animated-dropdown__menu',
        positionClasses[position] || positionClasses['bottom-left']
    ].join(' ');

    return (
        <div className={dropdownClasses} ref={dropdownRef} {...props}>
            <div 
                className="animated-dropdown__trigger"
                onClick={() => setIsOpen(!isOpen)}
            >
                {trigger}
            </div>
            <div className={menuClasses}>
                {items.map((item, index) => (
                    <a
                        key={index}
                        href={item.href || '#'}
                        className="animated-dropdown__item"
                        onClick={() => {
                            if (item.onClick) item.onClick();
                            setIsOpen(false);
                        }}
                    >
                        {item.icon && <span className="animated-dropdown__icon">{item.icon}</span>}
                        {item.label}
                    </a>
                ))}
            </div>
        </div>
    );
};

export default AnimatedDropdown;
""",
                'description': 'Animated dropdown with smooth transitions and positioning'
            },
            
            'loading_spinner': {
                'css': """
/* Loading Spinner */
.loading-spinner {
    position: relative;
    display: inline-block;
}

.loading-spinner__circle {
    border: 3px solid #f3f3f3;
    border-top: 3px solid #3b82f6;
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Spinner Sizes */
.loading-spinner--small .loading-spinner__circle {
    width: 16px;
    height: 16px;
}

.loading-spinner--medium .loading-spinner__circle {
    width: 24px;
    height: 24px;
}

.loading-spinner--large .loading-spinner__circle {
    width: 32px;
    height: 32px;
}

/* Dots Loading */
.loading-dots {
    display: inline-flex;
    align-items: center;
}

.loading-dots__dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background-color: #3b82f6;
    margin: 0 2px;
    animation: loading-dots 1.4s infinite ease-in-out both;
}

.loading-dots__dot:nth-child(1) { animation-delay: -0.32s; }
.loading-dots__dot:nth-child(2) { animation-delay: -0.16s; }

@keyframes loading-dots {
    0%, 80%, 100% { 
        transform: scale(0);
    } 40% { 
        transform: scale(1);
    }
}

/* Pulse Loading */
.loading-pulse {
    width: 40px;
    height: 40px;
    background-color: #3b82f6;
    border-radius: 50%;
    animation: loading-pulse 1s infinite ease-in-out;
}

@keyframes loading-pulse {
    0% {
        transform: scale(0);
        opacity: 1;
    }
    100% {
        transform: scale(1);
        opacity: 0;
    }
}
""",
                'jsx': """
import React from 'react';

const LoadingSpinner = ({ 
    type = 'circle', 
    size = 'medium', 
    color = 'blue',
    text = '',
    className = '',
    ...props 
}) => {
    const spinnerClasses = [
        `loading-spinner loading-spinner--${size}`,
        className
    ].join(' ');

    const colorClasses = {
        blue: 'border-t-blue-500',
        green: 'border-t-green-500',
        red: 'border-t-red-500',
        purple: 'border-t-purple-500'
    };

    const renderSpinner = () => {
        switch (type) {
            case 'dots':
                return (
                    <div className="loading-dots">
                        <div className="loading-dots__dot"></div>
                        <div className="loading-dots__dot"></div>
                        <div className="loading-dots__dot"></div>
                    </div>
                );
            case 'pulse':
                return <div className="loading-pulse"></div>;
            default:
                return (
                    <div className={`loading-spinner__circle border-t-transparent ${colorClasses[color] || colorClasses.blue}`}></div>
                );
        }
    };

    return (
        <div className={spinnerClasses} {...props}>
            {renderSpinner()}
            {text && <span className="ml-2 text-sm text-gray-600">{text}</span>}
        </div>
    );
};

export default LoadingSpinner;
""",
                'description': 'Multiple loading spinner types with animations'
            }
        }
    
    def _initialize_design_systems(self) -> Dict:
        """Initialize design systems for consistent styling"""
        return {
            'material_design_3': {
                'colors': {
                    'primary': '#6750A4',
                    'on_primary': '#FFFFFF',
                    'primary_container': '#EADDFF',
                    'on_primary_container': '#21005D',
                    'secondary': '#625B71',
                    'on_secondary': '#FFFFFF',
                    'secondary_container': '#E8DEF8',
                    'on_secondary_container': '#1D192B',
                    'tertiary': '#7D5260',
                    'on_tertiary': '#FFFFFF',
                    'tertiary_container': '#FFD8E4',
                    'on_tertiary_container': '#31111D',
                    'error': '#BA1A1A',
                    'on_error': '#FFFFFF',
                    'error_container': '#FFDAD6',
                    'on_error_container': '#410002',
                    'background': '#FFFBFE',
                    'on_background': '#1C1B1F',
                    'surface': '#FFFBFE',
                    'on_surface': '#1C1B1F',
                    'surface_variant': '#E7E0EC',
                    'on_surface_variant': '#49454F',
                    'outline': '#79747E',
                    'surface_brightness': '#FFFBFE',
                    'surface_tint': '#6750A4'
                },
                'typography': {
                    'display_large': {
                        'font_size': '57px',
                        'line_height': '64px',
                        'font_weight': '400',
                        'letter_spacing': '-0.25px'
                    },
                    'display_medium': {
                        'font_size': '45px',
                        'line_height': '52px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'display_small': {
                        'font_size': '36px',
                        'line_height': '44px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'headline_large': {
                        'font_size': '32px',
                        'line_height': '40px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'headline_medium': {
                        'font_size': '28px',
                        'line_height': '36px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'headline_small': {
                        'font_size': '24px',
                        'line_height': '32px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'title_large': {
                        'font_size': '22px',
                        'line_height': '28px',
                        'font_weight': '400',
                        'letter_spacing': '0px'
                    },
                    'title_medium': {
                        'font_size': '16px',
                        'line_height': '24px',
                        'font_weight': '500',
                        'letter_spacing': '0.15px'
                    },
                    'title_small': {
                        'font_size': '14px',
                        'line_height': '20px',
                        'font_weight': '500',
                        'letter_spacing': '0.1px'
                    },
                    'body_large': {
                        'font_size': '16px',
                        'line_height': '24px',
                        'font_weight': '400',
                        'letter_spacing': '0.5px'
                    },
                    'body_medium': {
                        'font_size': '14px',
                        'line_height': '20px',
                        'font_weight': '400',
                        'letter_spacing': '0.25px'
                    },
                    'body_small': {
                        'font_size': '12px',
                        'line_height': '16px',
                        'font_weight': '400',
                        'letter_spacing': '0.4px'
                    },
                    'label_large': {
                        'font_size': '14px',
                        'line_height': '20px',
                        'font_weight': '500',
                        'letter_spacing': '0.1px'
                    },
                    'label_medium': {
                        'font_size': '12px',
                        'line_height': '16px',
                        'font_weight': '500',
                        'letter_spacing': '0.5px'
                    },
                    'label_small': {
                        'font_size': '11px',
                        'line_height': '16px',
                        'font_weight': '500',
                        'letter_spacing': '0.5px'
                    }
                },
                'spacing': {
                    'xs': '4px',
                    'sm': '8px',
                    'md': '16px',
                    'lg': '24px',
                    'xl': '32px',
                    'xxl': '48px'
                },
                'elevation': {
                    'level_0': 'none',
                    'level_1': '0px 2px 1px -1px rgba(0,0,0,0.2), 0px 1px 1px 0px rgba(0,0,0,0.14), 0px 1px 3px 0px rgba(0,0,0,0.12)',
                    'level_2': '0px 3px 1px -2px rgba(0,0,0,0.2), 0px 2px 2px 0px rgba(0,0,0,0.14), 0px 1px 5px 0px rgba(0,0,0,0.12)',
                    'level_3': '0px 3px 3px -2px rgba(0,0,0,0.2), 0px 3px 4px 0px rgba(0,0,0,0.14), 0px 1px 8px 0px rgba(0,0,0,0.12)',
                    'level_4': '0px 2px 4px -1px rgba(0,0,0,0.2), 0px 4px 5px 0px rgba(0,0,0,0.14), 0px 1px 10px 0px rgba(0,0,0,0.12)',
                    'level_5': '0px 4px 5px -2px rgba(0,0,0,0.2), 0px 7px 10px 1px rgba(0,0,0,0.14), 0px 2px 16px 1px rgba(0,0,0,0.12)'
                }
            },
            
            'neumorphism': {
                'colors': {
                    'primary': '#e0e0e0',
                    'secondary': '#f5f5f5',
                    'accent': '#3b82f6',
                    'text_primary': '#2d3748',
                    'text_secondary': '#4a5568',
                    'background': '#d1d5db'
                },
                'shadows': {
                    'light': '9px 9px 18px #bebebe, -9px -9px 18px #ffffff',
                    'medium': '12px 12px 24px #b3b3b3, -12px -12px 24px #ffffff',
                    'dark': '15px 15px 30px #a6a6a6, -15px -15px 30px #ffffff',
                    'pressed': 'inset 5px 5px 10px #bebebe, inset -5px -5px 10px #ffffff'
                },
                'border_radius': {
                    'small': '8px',
                    'medium': '12px',
                    'large': '16px',
                    'extra_large': '24px'
                }
            },
            
            'glassmorphism': {
                'colors': {
                    'background': 'rgba(255, 255, 255, 0.25)',
                    'background_dark': 'rgba(0, 0, 0, 0.25)',
                    'border': 'rgba(255, 255, 255, 0.18)',
                    'border_dark': 'rgba(255, 255, 255, 0.1)',
                    'shadow': '0 8px 32px 0 rgba(31, 38, 135, 0.37)',
                    'shadow_dark': '0 8px 32px 0 rgba(0, 0, 0, 0.37)'
                },
                'backdrop_filter': {
                    'light': 'blur(10px)',
                    'medium': 'blur(16px)',
                    'heavy': 'blur(24px)'
                }
            },
            
            'modern_minimal': {
                'colors': {
                    'primary': '#000000',
                    'secondary': '#666666',
                    'accent': '#007AFF',
                    'background': '#FFFFFF',
                    'surface': '#F8F9FA',
                    'text_primary': '#000000',
                    'text_secondary': '#666666',
                    'border': '#E5E5E5'
                },
                'typography': {
                    'font_family': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
                    'sizes': {
                        'xs': '12px',
                        'sm': '14px',
                        'base': '16px',
                        'lg': '18px',
                        'xl': '20px',
                        '2xl': '24px',
                        '3xl': '30px',
                        '4xl': '36px'
                    }
                },
                'spacing': {
                    'xs': '4px',
                    'sm': '8px',
                    'md': '16px',
                    'lg': '24px',
                    'xl': '32px',
                    '2xl': '48px'
                },
                'border_radius': {
                    'none': '0px',
                    'sm': '4px',
                    'md': '8px',
                    'lg': '12px',
                    'xl': '16px',
                    'full': '9999px'
                }
            }
        }
    
    def generate_animation_css(self, animation_type: str, options: Dict = None) -> str:
        """
        Generate CSS for specific animations
        
        Args:
            animation_type: Type of animation
            options: Animation options (duration, delay, easing, etc.)
            
        Returns:
            CSS string for the animation
        """
        try:
            animation = self.animation_library.get(animation_type)
            if not animation:
                return ""
            
            css = animation['css']
            
            # Apply options if provided
            if options:
                duration = options.get('duration', '0.6s')
                delay = options.get('delay', '0s')
                easing = options.get('easing', 'cubic-bezier(0.25, 0.46, 0.45, 0.94)')
                
                # Replace default values
                css = css.replace('0.6s', duration)
                css = css.replace('0s', delay)
                if 'cubic-bezier(0.25, 0.46, 0.45, 0.94)' in css:
                    css = css.replace('cubic-bezier(0.25, 0.46, 0.45, 0.94)', easing)
            
            return css
            
        except Exception as e:
            self.logger.error(f"Error generating animation CSS: {e}")
            return ""
    
    def generate_component_files(self, component_name: str, output_path: str) -> Dict:
        """
        Generate modern component files with styling
        
        Args:
            component_name: Name of the component
            output_path: Directory to save files
            
        Returns:
            Dictionary with generation results
        """
        try:
            os.makedirs(output_path, exist_ok=True)
            
            component = self.component_templates.get(component_name)
            if not component:
                return {
                    'success': False,
                    'error': f'Component template {component_name} not found'
                }
            
            # Generate CSS file
            css_file = os.path.join(output_path, f'{component_name}.css')
            with open(css_file, 'w') as f:
                f.write(component['css'])
            
            # Generate JSX file
            jsx_file = os.path.join(output_path, f'{component_name}.jsx')
            with open(jsx_file, 'w') as f:
                f.write(component['jsx'])
            
            # Generate documentation
            doc_file = os.path.join(output_path, f'{component_name}_docs.md')
            doc_content = f"""# {component_name.replace('_', ' ').title()} Component

{component['description']}

## Usage

```jsx
import {component_name} from './components/{component_name}';

function App() {{
    return (
        <{component_name}>
            Component content
        </{component_name}>
    );
}}
```

## Props

- **variant**: Button variant (primary, secondary, success, danger)
- **size**: Button size (small, medium, large)
- **disabled**: Whether the button is disabled
- **onClick**: Click handler function

## Styling

Include the CSS file in your project:

```css
@import './{component_name}.css';
```

## Examples

{self._generate_component_examples(component_name)}
"""
            
            with open(doc_file, 'w') as f:
                f.write(doc_content)
            
            self.logger.info(f"Generated component files for {component_name}")
            
            return {
                'success': True,
                'component_name': component_name,
                'files_created': [
                    css_file,
                    jsx_file,
                    doc_file
                ],
                'message': f'Component {component_name} generated successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error generating component files: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _generate_component_examples(self, component_name: str) -> str:
        """Generate usage examples for components"""
        examples = {
            'modern_button': """
```jsx
// Primary button
<ModernButton variant="primary" onClick={handleClick}>
    Click Me
</ModernButton>

// Secondary button with icon
<ModernButton variant="secondary" icon={<Icon />}>
    Secondary
</ModernButton>

// Large success button
<ModernButton variant="success" size="large">
    Success
</ModernButton>

// Disabled danger button
<ModernButton variant="danger" disabled>
    Disabled
</ModernButton>
```""",
            
            'glass_card': """
```jsx
// Light glass card
<GlassCard title="Light Card">
    This is a light glassmorphism card with a subtle background blur effect.
</GlassCard>

// Dark glass card
<GlassCard dark title="Dark Card">
    This is a dark glassmorphism card for dark themes.
</GlassCard>

// Card without title
<GlassCard>
    Just content without a header section.
</GlassCard>
```""",
            
            'animated_dropdown': """
```jsx
// Basic dropdown
<AnimatedDropdown
    trigger={<button>Menu</button>}
    items={[
        { label: 'Profile', href: '/profile' },
        { label: 'Settings', href: '/settings' },
        { label: 'Logout', onClick: handleLogout }
    ]}
/>

// Dropdown with icons
<AnimatedDropdown
    trigger={<button>Actions</button>}
    position="bottom-right"
    items={[
        { label: 'Edit', icon: <EditIcon />, onClick: handleEdit },
        { label: 'Delete', icon: <DeleteIcon />, onClick: handleDelete }
    ]}
/>
```""",
            
            'loading_spinner': """
```jsx
// Circle spinner
<LoadingSpinner type="circle" size="medium" color="blue" text="Loading..." />

// Dots spinner
<LoadingSpinner type="dots" size="small" />

// Pulse spinner
<LoadingSpinner type="pulse" size="large" color="purple" />
```"""
        }
        
        return examples.get(component_name, "```jsx\n// Component examples will be generated here\n```")
    
    def generate_design_system_css(self, design_system: str, output_path: str) -> Dict:
        """
        Generate CSS from design system
        
        Args:
            design_system: Name of the design system
            output_path: Directory to save CSS file
            
        Returns:
            Dictionary with generation results
        """
        try:
            system = self.design_systems.get(design_system)
            if not system:
                return {
                    'success': False,
                    'error': f'Design system {design_system} not found'
                }
            
            os.makedirs(output_path, exist_ok=True)
            
            css_content = f"/* {design_system.replace('_', ' ').title()} Design System */\n\n"
            
            # Generate CSS custom properties
            css_content += ":root {\n"
            
            # Colors
            if 'colors' in system:
                css_content += "  /* Colors */\n"
                for color_name, color_value in system['colors'].items():
                    css_content += f"  --color-{color_name.replace('_', '-')}: {color_value};\n"
                css_content += "\n"
            
            # Typography
            if 'typography' in system:
                css_content += "  /* Typography */\n"
                if 'font_family' in system['typography']:
                    css_content += f"  --font-family: {system['typography']['font_family']};\n"
                
                if 'sizes' in system['typography']:
                    for size_name, size_value in system['typography']['sizes'].items():
                        css_content += f"  --font-size-{size_name}: {size_value};\n"
                css_content += "\n"
            
            # Spacing
            if 'spacing' in system:
                css_content += "  /* Spacing */\n"
                for space_name, space_value in system['spacing'].items():
                    css_content += f"  --space-{space_name}: {space_value};\n"
                css_content += "\n"
            
            # Elevation/Shadows
            if 'elevation' in system:
                css_content += "  /* Elevation */\n"
                for level, shadow in system['elevation'].items():
                    css_content += f"  --elevation-{level.replace('_', '-')}: {shadow};\n"
                css_content += "\n"
            
            css_content += "}\n\n"
            
            # Generate utility classes
            css_content += "/* Utility Classes */\n\n"
            
            if 'colors' in system:
                css_content += "/* Color Classes */\n"
                for color_name in system['colors'].keys():
                    css_content += f".text-{color_name.replace('_', '-')} {{ color: var(--color-{color_name.replace('_', '-')}); }}\n"
                    css_content += f".bg-{color_name.replace('_', '-')} {{ background-color: var(--color-{color_name.replace('_', '-')}); }}\n"
                css_content += "\n"
            
            if 'spacing' in system:
                css_content += "/* Spacing Classes */\n"
                for space_name in system['spacing'].keys():
                    css_content += f".p-{space_name} {{ padding: var(--space-{space_name}); }}\n"
                    css_content += f".m-{space_name} {{ margin: var(--space-{space_name}); }}\n"
                css_content += "\n"
            
            # Save CSS file
            css_file = os.path.join(output_path, f'{design_system}_design_system.css')
            with open(css_file, 'w') as f:
                f.write(css_content)
            
            # Generate documentation
            doc_content = f"""# {design_system.replace('_', ' ').title()} Design System

This design system provides consistent styling variables and utility classes.

## CSS Custom Properties

### Colors
{self._generate_color_docs(system.get('colors', {}))}

### Typography
{self._generate_typography_docs(system.get('typography', {}))}

### Spacing
{self._generate_spacing_docs(system.get('spacing', {}))}

## Usage

```css
@import './{design_system}_design_system.css';

.my-component {{
    color: var(--color-primary);
    padding: var(--space-md);
    font-family: var(--font-family);
}}
```

## Utility Classes

```css
.text-primary {{ color: var(--color-primary); }}
.bg-primary {{ background-color: var(--color-primary); }}
.p-md {{ padding: var(--space-md); }}
.m-lg {{ margin: var(--space-lg); }}
```
"""
            
            doc_file = os.path.join(output_path, f'{design_system}_design_system.md')
            with open(doc_file, 'w') as f:
                f.write(doc_content)
            
            self.logger.info(f"Generated design system CSS for {design_system}")
            
            return {
                'success': True,
                'design_system': design_system,
                'files_created': [css_file, doc_file],
                'message': f'Design system {design_system} generated successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error generating design system CSS: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _generate_color_docs(self, colors: Dict) -> str:
        """Generate documentation for colors"""
        if not colors:
            return "No colors defined."
        
        doc = ""
        for color_name, color_value in colors.items():
            doc += f"- `--color-{color_name.replace('_', '-')}`: `{color_value}`\n"
        return doc
    
    def _generate_typography_docs(self, typography: Dict) -> str:
        """Generate documentation for typography"""
        if not typography:
            return "No typography defined."
        
        doc = ""
        if 'font_family' in typography:
            doc += f"- Font Family: `{typography['font_family']}`\n"
        
        if 'sizes' in typography:
            doc += "- Font Sizes:\n"
            for size_name, size_value in typography['sizes'].items():
                doc += f"  - `--font-size-{size_name}`: `{size_value}`\n"
        
        return doc
    
    def _generate_spacing_docs(self, spacing: Dict) -> str:
        """Generate documentation for spacing"""
        if not spacing:
            return "No spacing defined."
        
        doc = ""
        for space_name, space_value in spacing.items():
            doc += f"- `--space-{space_name}`: `{space_value}`\n"
        return doc
    
    def create_responsive_grid(self, columns: int, gap: str = '1rem', breakpoint: str = 'md') -> str:
        """Create responsive grid CSS"""
        grid_css = f"""
/* Responsive Grid */
.responsive-grid {{
    display: grid;
    grid-template-columns: repeat({columns}, 1fr);
    gap: {gap};
}}

@media (max-width: 768px) {{
    .responsive-grid {{
        grid-template-columns: 1fr;
    }}
}}

@media (min-width: 769px) and (max-width: 1024px) {{
    .responsive-grid {{
        grid-template-columns: repeat(2, 1fr);
    }}
}}

@media (min-width: 1025px) {{
    .responsive-grid {{
        grid-template-columns: repeat({columns}, 1fr);
    }}
}}
"""
        return grid_css
    
    def generate_micro_interactions(self, interaction_type: str) -> str:
        """Generate micro-interaction CSS"""
        interactions = {
            'button_ripple': """
.ripple {
    position: relative;
    overflow: hidden;
    transform: translate3d(0, 0, 0);
}

.ripple:after {
    content: "";
    display: block;
    position: absolute;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    pointer-events: none;
    background-image: radial-gradient(circle, #fff 10%, transparent 10.01%);
    background-repeat: no-repeat;
    background-position: 50%;
    transform: scale(10, 10);
    opacity: 0;
    transition: transform .5s, opacity 1s;
}

.ripple:active:after {
    transform: scale(0, 0);
    opacity: .3;
    transition: 0s;
}
""",
            
            'like_animation': """
.like-button {
    cursor: pointer;
    transition: all 0.3s ease;
}

.like-button:hover {
    transform: scale(1.1);
}

.like-button.liked {
    color: #e53e3e;
    animation: heartBeat 0.6s ease-in-out;
}

@keyframes heartBeat {
    0% { transform: scale(1); }
    14% { transform: scale(1.3); }
    28% { transform: scale(1); }
    42% { transform: scale(1.3); }
    70% { transform: scale(1); }
}
""",
            
            'notification_slide': """
.notification {
    position: fixed;
    top: 20px;
    right: 20px;
    background: white;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    transform: translateX(400px);
    opacity: 0;
    transition: all 0.3s ease;
    z-index: 1000;
}

.notification.show {
    transform: translateX(0);
    opacity: 1;
}

.notification.hide {
    transform: translateX(400px);
    opacity: 0;
}
""",
            
            'accordion_animation': """
.accordion-item {
    border-bottom: 1px solid #e2e8f0;
}

.accordion-header {
    cursor: pointer;
    padding: 1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    transition: background-color 0.2s ease;
}

.accordion-header:hover {
    background-color: #f7fafc;
}

.accordion-content {
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.3s ease;
}

.accordion-content.open {
    max-height: 500px;
}

.accordion-icon {
    transition: transform 0.3s ease;
}

.accordion-icon.rotate {
    transform: rotate(180deg);
}
"""
        }
        
        return interactions.get(interaction_type, "")
    
    def generate_css_animations_library(self) -> str:
        """Generate complete CSS animations library"""
        library_css = "/* Advanced CSS Animations Library */\n\n"
        
        # Add all animations
        for animation_name, animation_data in self.animation_library.items():
            library_css += f"/* {animation_name.replace('_', ' ').title()} */\n"
            library_css += animation_data['css']
            library_css += "\n"
        
        # Add responsive utilities
        library_css += """
/* Animation Utilities */
.animate-on-scroll {
    opacity: 0;
    transform: translateY(30px);
    transition: all 0.6s ease;
}

.animate-on-scroll.in-view {
    opacity: 1;
    transform: translateY(0);
}

/* Performance Optimizations */
.will-change-transform {
    will-change: transform;
}

.will-change-opacity {
    will-change: opacity;
}

/* Reduced Motion */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}
"""
        
        return library_css
    
    def get_animation_recommendations(self, project_type: str) -> List[str]:
        """Get animation recommendations based on project type"""
        recommendations = {
            'ecommerce': [
                'hover_lift',
                'hover_scale',
                'loading_spinner',
                'progress_bar',
                'notification_slide'
            ],
            'portfolio': [
                'fade_in',
                'slide_in_up',
                'zoom_in',
                'bounce_in',
                'glassmorphism'
            ],
            'dashboard': [
                'fade_in',
                'slide_in_right',
                'pulse',
                'skeleton',
                'neumorphism'
            ],
            'blog': [
                'slide_in_left',
                'fade_in',
                'hover_lift',
                'shimmer',
                'neumorphism'
            ],
            'chat': [
                'slide_in_up',
                'typing_indicator',
                'pulse',
                'hover_scale',
                'floating'
            ],
            'video': [
                'fade_in',
                'zoom_in',
                'hover_scale',
                'glassmorphism',
                'progress_bar'
            ]
        }
        
        return recommendations.get(project_type, [
            'fade_in',
            'hover_lift',
            'loading_spinner',
            'pulse'
        ])


# Singleton instance
advanced_styling_agent = AdvancedStylingAgent()