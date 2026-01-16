import json
import re
from typing import Dict, List

from huggingface_hub import InferenceClient

from config.settings import settings
from config.prompts import prompts
from .content_generator_agent import content_generator


class ProjectAnalyzer:
    """
    Analyzes user intent and produces a
    structured, deterministic project blueprint.
    """

    def __init__(self):
        self.client = InferenceClient(
            model=settings.ANALYZER_MODEL,
            token=settings.HF_TOKEN if settings.HF_TOKEN else None
        )

    # --------------------------------------------------
    # PUBLIC API
    # --------------------------------------------------

    def analyze(self, user_prompt: str) -> Dict:
        print("🧠 Analyzing project requirements...")

        try:
            prompt = prompts.ANALYZER_PROMPT.format(user_prompt=user_prompt)

            result = self.client.text_generation(
                prompt,
                max_new_tokens=2048,
                temperature=0.3,
                do_sample=True,
                return_full_text=False
            )

            text = self._extract_text(result)
            analysis = self._extract_json(text)

            if not analysis:
                raise ValueError("AI JSON extraction failed")

            analysis = self._normalize_analysis(analysis, user_prompt)
            
            # Generate comprehensive content using the content generator
            print("📝 Generating comprehensive content...")
            content = content_generator.generate_comprehensive_content(analysis)
            analysis['enhanced_content'] = content
            
            # Enhance the analysis with rich website structure
            analysis = self._enhance_website_structure(analysis)

            print("✅ Analysis complete with comprehensive content")
            return analysis

        except Exception as e:
            print(f"⚠️ AI analysis failed, using fallback: {e}")
            fallback_analysis = self._fallback_analysis(user_prompt)
            
            # Still generate content for fallback
            try:
                content = content_generator.generate_comprehensive_content(fallback_analysis)
                fallback_analysis['enhanced_content'] = content
            except Exception as content_error:
                print(f"⚠️ Content generation failed in fallback: {content_error}")
            
            return fallback_analysis

    # --------------------------------------------------
    # EXTRACTION HELPERS
    # --------------------------------------------------

    def _extract_text(self, result) -> str:
        if isinstance(result, str):
            return result
        if isinstance(result, list) and result:
            return result[0].get("generated_text", "")
        if isinstance(result, dict):
            return result.get("generated_text", "")
        return ""

    def _extract_json(self, text: str) -> Dict:
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return self._find_json_block(text)

    def _find_json_block(self, text: str) -> Dict:
        stack = []
        start = None

        for i, ch in enumerate(text):
            if ch == "{":
                if not stack:
                    start = i
                stack.append(ch)
            elif ch == "}":
                if stack:
                    stack.pop()
                    if not stack and start is not None:
                        try:
                            return json.loads(text[start:i + 1])
                        except Exception:
                            pass
        return None

    # --------------------------------------------------
    # NORMALIZATION
    # --------------------------------------------------

    def _normalize_analysis(self, analysis: Dict, user_prompt: str) -> Dict:
        analysis.setdefault("project_type", "web_application")
        analysis.setdefault("description", user_prompt)

        analysis["project_name"] = self._generate_project_name(
            analysis.get("project_name", user_prompt)
        )

        analysis.setdefault("features", [])
        analysis.setdefault("tech_stack", self._default_tech_stack())
        analysis.setdefault("folder_structure", self._folder_structure())
        analysis.setdefault("dependencies", self._dependencies())
        analysis.setdefault("environment_variables", [
            "MONGODB_URI", "JWT_SECRET", "PORT", "NODE_ENV"
        ])

        analysis["estimated_complexity"] = self._normalize_complexity(
            analysis.get("estimated_complexity", "medium")
        )

        analysis["api_endpoints"] = analysis.get(
            "api_endpoints",
            self._generate_api_endpoints(analysis["features"])
        )

        analysis["database_schema"] = analysis.get(
            "database_schema",
            self._generate_db_schema(analysis["features"])
        )

        return analysis

    def _enhance_website_structure(self, analysis: Dict) -> Dict:
        """
        Enhance the analysis with comprehensive enterprise-level website structure
        """
        enhanced_content = analysis.get('enhanced_content', {})
        
        # Extract enhanced website structure
        website_structure = enhanced_content.get('website_structure', {})
        
        # Generate comprehensive page analysis with enterprise features
        enhanced_pages = []
        for page in website_structure.get('pages', []):
            enhanced_page = {
                "name": page['name'],
                "route": page['route'],
                "layout": self._get_page_layout(page['name'], website_structure.get('layout')),
                "protected": self._is_page_protected(page['name']),
                "seo_optimized": self._is_seo_optimized(page['name']),
                "components": self._get_page_components(page['name'], analysis.get('project_type')),
                "content_type": self._get_content_type(page['name']),
                "seo_title": self._generate_page_seo_title(page['name'], analysis.get('project_name', '')),
                "meta_description": self._generate_meta_description(page['name'], analysis.get('project_name', '')),
                "keywords": self._generate_keywords(page['name'], analysis.get('project_name', '')),
                "animations": self._get_page_animations(page['name']),
                "content_sections": self._generate_content_sections(page['name'], analysis.get('project_type')),
                "responsive_breakpoints": self._get_responsive_breakpoints(),
                "accessibility_features": self._get_accessibility_features(page['name']),
                "performance_optimizations": self._get_performance_optimizations(page['name']),
                "analytics_tracking": self._get_analytics_tracking(page['name']),
                "social_media_integration": self._get_social_media_integration(page['name']),
                "description": page.get('description', '')
            }
            enhanced_pages.append(enhanced_page)
        
        # Add enterprise-level analysis sections
        analysis.update({
            'pages': enhanced_pages,
            'layout_type': website_structure.get('layout', 'application'),
            'theme': website_structure.get('theme', 'modern'),
            'design_system': self._generate_design_system(),
            'component_library': self._generate_component_library(),
            'styling_architecture': self._generate_styling_architecture(),
            'animation_system': self._generate_animation_system(),
            'navigation_structure': self._generate_navigation_structure(enhanced_pages),
            'content_management': self._generate_content_management(),
            'component_specs': enhanced_content.get('component_specs', {}),
            'sample_data': enhanced_content.get('content_data', {}),
            'navigation': enhanced_content.get('navigation', {}),
            'seo_content': enhanced_content.get('seo_content', {}),
            'progressive_web_app': self._generate_pwa_features(),
            'internationalization': self._generate_i18n_features(),
            'accessibility_compliance': self._generate_accessibility_compliance()
        })
        
        return analysis

    def _is_page_protected(self, page_name: str) -> bool:
        """Determine if a page requires authentication"""
        protected_pages = ['Dashboard', 'Profile', 'Settings', 'Admin', 'Orders', 'Messages']
        return page_name in protected_pages

    def _get_page_layout(self, page_name: str, default_layout: str) -> str:
        """Determine the layout type for a page"""
        layout_mapping = {
            'Dashboard': 'dashboard',
            'Home': 'landing',
            'Profile': 'profile',
            'Login': 'auth',
            'Register': 'auth',
            'Cart': 'ecommerce',
            'Checkout': 'ecommerce',
            'Products': 'catalog',
            'Blog': 'blog',
            'Contact': 'contact'
        }
        return layout_mapping.get(page_name, default_layout)

    def _get_page_components(self, page_name: str, project_type: str) -> List[str]:
        """Get the list of components needed for a page"""
        component_mapping = {
            'Dashboard': ['StatCard', 'Chart', 'RecentActivity', 'QuickActions'],
            'Home': ['Hero', 'FeatureSection', 'Testimonial', 'CallToAction'],
            'Products': ['ProductGrid', 'FilterSidebar', 'SearchBar', 'Pagination'],
            'Profile': ['ProfileHeader', 'ProfileForm', 'ProfileStats'],
            'Blog': ['PostList', 'PostCard', 'Sidebar', 'Search'],
            'Contact': ['ContactForm', 'ContactInfo', 'Map']
        }
        
        return component_mapping.get(page_name, ['GenericContent'])

    def _get_content_type(self, page_name: str) -> str:
        """Determine the content type for SEO and structure"""
        content_types = {
            'Home': 'landing',
            'Dashboard': 'application',
            'Products': 'catalog',
            'Blog': 'blog',
            'About': 'informational',
            'Contact': 'form',
            'Profile': 'user_generated'
        }
        return content_types.get(page_name, 'standard')

    def _generate_page_seo_title(self, page_name: str, project_name: str) -> str:
        """Generate SEO title for a page"""
        if page_name == 'Home':
            return f"{project_name} - Welcome"
        return f"{page_name} - {project_name}"

    def _is_seo_optimized(self, page_name: str) -> bool:
        """Determine if page should be SEO optimized"""
        seo_pages = ['Home', 'About', 'Products', 'Services', 'Blog', 'Contact']
        return page_name in seo_pages

    def _generate_meta_description(self, page_name: str, project_name: str) -> str:
        """Generate meta description for a page"""
        descriptions = {
            'Home': f'Welcome to {project_name} - Discover our amazing features and services.',
            'About': f'Learn more about {project_name} and our mission.',
            'Products': f'Explore our wide range of products at {project_name}.',
            'Services': f'Discover the professional services offered by {project_name}.',
            'Blog': f'Read the latest articles and insights from {project_name}.',
            'Contact': f'Get in touch with {project_name} - We\'d love to hear from you.'
        }
        return descriptions.get(page_name, f'Learn more about {project_name} on our {page_name} page.')

    def _generate_keywords(self, page_name: str, project_name: str) -> List[str]:
        """Generate SEO keywords for a page"""
        base_keywords = [project_name.lower(), 'modern', 'professional']
        
        page_keywords = {
            'Home': ['welcome', 'homepage', 'features', 'services'],
            'About': ['about', 'company', 'mission', 'team', 'story'],
            'Products': ['products', 'catalog', 'shop', 'store', 'items'],
            'Services': ['services', 'solutions', 'consulting', 'support'],
            'Blog': ['blog', 'articles', 'news', 'insights', 'updates'],
            'Contact': ['contact', 'support', 'help', 'reach', 'get in touch']
        }
        
        return base_keywords + page_keywords.get(page_name, ['page', 'content'])

    def _get_page_animations(self, page_name: str) -> List[str]:
        """Get animations for a page"""
        animations = {
            'Home': ['fade_in', 'slide_up', 'scale_in', 'stagger_children'],
            'About': ['fade_in', 'slide_left', 'parallax'],
            'Products': ['fade_in', 'grid_animation', 'hover_effects'],
            'Services': ['fade_in', 'slide_up', 'counter_animation'],
            'Blog': ['fade_in', 'card_flip', 'read_more_reveal'],
            'Contact': ['form_focus', 'submit_success', 'map_reveal']
        }
        return animations.get(page_name, ['fade_in'])

    def _generate_content_sections(self, page_name: str, project_type: str) -> List[Dict]:
        """Generate content sections for a page"""
        sections = {
            'Home': [
                {
                    'type': 'hero',
                    'title': 'Welcome to Our Platform',
                    'subtitle': 'Building the future of web applications',
                    'cta_text': 'Get Started',
                    'background': 'gradient'
                },
                {
                    'type': 'features',
                    'title': 'Key Features',
                    'items': [
                        {'title': 'Fast Performance', 'description': 'Lightning-fast load times'},
                        {'title': 'Modern Design', 'description': 'Beautiful and intuitive interface'},
                        {'title': 'Secure', 'description': 'Enterprise-grade security'},
                        {'title': 'Scalable', 'description': 'Grows with your business'}
                    ]
                },
                {
                    'type': 'testimonials',
                    'title': 'What Our Users Say',
                    'items': [
                        {'quote': 'Amazing platform!', 'author': 'John Doe', 'role': 'CEO'},
                        {'quote': 'Game changer!', 'author': 'Jane Smith', 'role': 'Developer'}
                    ]
                }
            ],
            'About': [
                {
                    'type': 'page_header',
                    'title': 'About Us',
                    'subtitle': 'Our story and mission'
                },
                {
                    'type': 'company_story',
                    'title': 'Our Story',
                    'content': 'Founded with a vision to revolutionize web development...'
                },
                {
                    'type': 'team',
                    'title': 'Meet Our Team',
                    'members': [
                        {'name': 'John Doe', 'role': 'CEO', 'bio': 'Visionary leader...'},
                        {'name': 'Jane Smith', 'role': 'CTO', 'bio': 'Technical expert...'}
                    ]
                }
            ]
        }
        return sections.get(page_name, [{'type': 'generic', 'title': page_name}])

    def _get_responsive_breakpoints(self) -> Dict[str, str]:
        """Get responsive design breakpoints"""
        return {
            'mobile': '320px',
            'tablet': '768px',
            'desktop': '1024px',
            'wide': '1440px'
        }

    def _get_accessibility_features(self, page_name: str) -> List[str]:
        """Get accessibility features for a page"""
        features = [
            'keyboard_navigation',
            'screen_reader_support',
            'high_contrast_mode',
            'focus_indicators',
            'alt_text_for_images',
            'aria_labels',
            'semantic_html'
        ]
        
        # Add page-specific features
        if page_name in ['Contact', 'Forms']:
            features.extend(['form_labels', 'error_announcements'])
        
        return features

    def _get_performance_optimizations(self, page_name: str) -> List[str]:
        """Get performance optimizations for a page"""
        optimizations = [
            'lazy_loading',
            'code_splitting',
            'image_optimization',
            'css_optimization',
            'js_optimization',
            'caching_headers'
        ]
        
        # Add specific optimizations
        if page_name == 'Home':
            optimizations.extend(['critical_css', 'preload_resources'])
        
        return optimizations

    def _get_analytics_tracking(self, page_name: str) -> List[str]:
        """Get analytics tracking for a page"""
        tracking = [
            'page_views',
            'user_interactions',
            'conversion_tracking',
            'performance_metrics'
        ]
        
        # Add page-specific tracking
        if page_name in ['Products', 'Services']:
            tracking.extend(['product_views', 'add_to_cart'])
        
        return tracking

    def _get_social_media_integration(self, page_name: str) -> Dict[str, bool]:
        """Get social media integration features"""
        return {
            'share_buttons': page_name in ['Home', 'Products', 'Blog'],
            'social_login': page_name in ['Login', 'Register'],
            'embedded_posts': page_name == 'Blog',
            'social_feeds': page_name == 'Home'
        }

    def _generate_design_system(self) -> Dict:
        """Generate comprehensive design system"""
        return {
            'colors': {
                'primary': {
                    '50': '#eff6ff',
                    '100': '#dbeafe',
                    '500': '#3b82f6',
                    '600': '#2563eb',
                    '900': '#1e3a8a'
                },
                'secondary': {
                    '50': '#f9fafb',
                    '100': '#f3f4f6',
                    '500': '#6b7280',
                    '600': '#4b5563',
                    '900': '#111827'
                },
                'accent': {
                    '50': '#fdf4ff',
                    '100': '#fae8ff',
                    '500': '#a855f7',
                    '600': '#9333ea',
                    '900': '#581c87'
                }
            },
            'typography': {
                'font_family': 'Inter, system-ui, sans-serif',
                'font_sizes': {
                    'xs': '0.75rem',
                    'sm': '0.875rem',
                    'base': '1rem',
                    'lg': '1.125rem',
                    'xl': '1.25rem',
                    '2xl': '1.5rem',
                    '3xl': '1.875rem',
                    '4xl': '2.25rem'
                },
                'font_weights': {
                    'normal': '400',
                    'medium': '500',
                    'semibold': '600',
                    'bold': '700'
                }
            },
            'spacing': {
                'scale': ['0', '0.25rem', '0.5rem', '0.75rem', '1rem', '1.25rem', '1.5rem', '2rem', '2.5rem', '3rem'],
                'container_max_width': '1280px'
            },
            'shadows': {
                'sm': '0 1px 2px 0 rgb(0 0 0 / 0.05)',
                'md': '0 4px 6px -1px rgb(0 0 0 / 0.1)',
                'lg': '0 10px 15px -3px rgb(0 0 0 / 0.1)',
                'xl': '0 20px 25px -5px rgb(0 0 0 / 0.1)'
            },
            'border_radius': {
                'none': '0',
                'sm': '0.125rem',
                'md': '0.375rem',
                'lg': '0.5rem',
                'xl': '0.75rem',
                '2xl': '1rem'
            }
        }

    def _generate_component_library(self) -> Dict:
        """Generate comprehensive component library specification"""
        return {
            'layout_components': [
                {
                    'name': 'AppLayout',
                    'description': 'Main application wrapper with navigation and footer',
                    'props': ['showNavigation', 'showFooter', 'maxWidth'],
                    'variants': ['default', 'fullWidth', 'centered']
                },
                {
                    'name': 'Navigation',
                    'description': 'Primary navigation component',
                    'props': ['items', 'orientation', 'mobileBreakpoint'],
                    'variants': ['horizontal', 'vertical', 'mobile']
                },
                {
                    'name': 'Sidebar',
                    'description': 'Secondary navigation sidebar',
                    'props': ['items', 'collapsed', 'width'],
                    'variants': ['collapsed', 'expanded', 'overlay']
                }
            ],
            'ui_components': [
                {
                    'name': 'Button',
                    'description': 'Versatile button component with multiple variants',
                    'props': ['variant', 'size', 'disabled', 'loading'],
                    'variants': ['primary', 'secondary', 'outline', 'ghost', 'link'],
                    'sizes': ['sm', 'md', 'lg', 'xl']
                },
                {
                    'name': 'Input',
                    'description': 'Form input component with validation',
                    'props': ['type', 'placeholder', 'error', 'label', 'icon'],
                    'variants': ['text', 'email', 'password', 'search', 'number'],
                    'sizes': ['sm', 'md', 'lg']
                },
                {
                    'name': 'Modal',
                    'description': 'Accessible modal dialog component',
                    'props': ['isOpen', 'onClose', 'title', 'size'],
                    'variants': ['sm', 'md', 'lg', 'xl', 'fullscreen'],
                    'features': ['backdrop', 'keyboard', 'animation']
                },
                {
                    'name': 'Card',
                    'description': 'Content container with optional header and footer',
                    'props': ['padding', 'shadow', 'bordered', 'hoverable'],
                    'variants': ['default', 'outlined', 'elevated']
                }
            ],
            'feedback_components': [
                {
                    'name': 'Alert',
                    'description': 'System feedback messages',
                    'props': ['variant', 'dismissible', 'icon'],
                    'variants': ['success', 'warning', 'error', 'info']
                },
                {
                    'name': 'Toast',
                    'description': 'Transient notification system',
                    'props': ['position', 'duration', 'action'],
                    'variants': ['top-right', 'top-left', 'bottom-right', 'bottom-left']
                },
                {
                    'name': 'Progress',
                    'description': 'Progress indicator with multiple styles',
                    'props': ['value', 'max', 'showLabel', 'animated'],
                    'variants': ['linear', 'circular', 'steps']
                }
            ],
            'data_display_components': [
                {
                    'name': 'Table',
                    'description': 'Data table with sorting and filtering',
                    'props': ['data', 'columns', 'sortable', 'filterable'],
                    'features': ['pagination', 'selection', 'export']
                },
                {
                    'name': 'Chart',
                    'description': 'Data visualization components',
                    'props': ['type', 'data', 'options'],
                    'variants': ['line', 'bar', 'pie', 'area', 'scatter']
                },
                {
                    'name': 'Pagination',
                    'description': 'Navigation for paginated data',
                    'props': ['currentPage', 'totalPages', 'onPageChange'],
                    'variants': ['numeric', 'simple', 'infinite']
                }
            ]
        }

    def _generate_styling_architecture(self) -> Dict:
        """Generate comprehensive styling architecture"""
        return {
            'approach': 'utility-first',
            'framework': 'Tailwind CSS',
            'customization': {
                'theme_extension': True,
                'component_classes': True,
                'design_tokens': True
            },
            'organization': {
                'base_styles': 'Global styles and CSS reset',
                'components': 'Component-specific styles',
                'utilities': 'Utility classes and helpers',
                'themes': 'Theme variations and dark mode'
            },
            'responsive_design': {
                'approach': 'mobile-first',
                'breakpoints': ['sm', 'md', 'lg', 'xl', '2xl'],
                'container_max_widths': {
                    'sm': '640px',
                    'md': '768px',
                    'lg': '1024px',
                    'xl': '1280px',
                    '2xl': '1536px'
                }
            },
            'animations': {
                'library': 'Framer Motion',
                'approach': 'CSS transitions and transforms',
                'patterns': ['fade', 'slide', 'scale', 'rotate', 'bounce']
            },
            'accessibility': {
                'focus_styles': 'Visible focus indicators',
                'reduced_motion': 'Respect user motion preferences',
                'contrast': 'WCAG AA compliant color contrast'
            }
        }

    def _generate_animation_system(self) -> Dict:
        """Generate comprehensive animation system"""
        return {
            'library': 'Framer Motion',
            'principles': {
                'purposeful': 'Animations serve a purpose',
                'subtle': 'Enhance rather than distract',
                'consistent': 'Uniform timing and easing',
                'performant': 'GPU-accelerated animations'
            },
            'timing': {
                'fast': '0.1s',
                'normal': '0.2s',
                'slow': '0.3s',
                'easing': 'cubic-bezier(0.4, 0.0, 0.2, 1)'
            },
            'patterns': {
                'entrance': ['fadeIn', 'slideUp', 'scaleIn'],
                'exit': ['fadeOut', 'slideDown', 'scaleOut'],
                'hover': ['lift', 'glow', 'tilt'],
                'loading': ['pulse', 'spin', 'bounce'],
                'feedback': ['shake', 'success', 'error']
            },
            'performance': {
                'gpu_acceleration': True,
                'will_change': True,
                'transform_only': True,
                'reduced_motion_support': True
            }
        }

    def _generate_navigation_structure(self, pages: List[Dict]) -> Dict:
        """Generate comprehensive navigation structure"""
        main_nav = []
        for page in pages:
            if not page['protected'] and page['name'] not in ['NotFound']:
                main_nav.append({
                    'name': page['name'],
                    'route': page['route'],
                    'icon': self._get_nav_icon(page['name']),
                    'badge': self._get_nav_badge(page['name'])
                })
        
        return {
            'primary': {
                'items': main_nav,
                'orientation': 'horizontal',
                'responsive': True,
                'mobile_breakpoint': 'md'
            },
            'secondary': {
                'items': [
                    {'name': 'Profile', 'route': '/profile', 'protected': True},
                    {'name': 'Settings', 'route': '/settings', 'protected': True}
                ],
                'orientation': 'vertical',
                'collapsed': True
            },
            'footer': {
                'columns': [
                    {
                        'title': 'Company',
                        'links': [
                            {'name': 'About', 'route': '/about'},
                            {'name': 'Contact', 'route': '/contact'},
                            {'name': 'Careers', 'route': '/careers'}
                        ]
                    },
                    {
                        'title': 'Legal',
                        'links': [
                            {'name': 'Privacy', 'route': '/privacy'},
                            {'name': 'Terms', 'route': '/terms'},
                            {'name': 'Cookies', 'route': '/cookies'}
                        ]
                    }
                ]
            },
            'breadcrumb': {
                'enabled': True,
                'separator': '/',
                'home_link': '/'
            }
        }

    def _get_nav_icon(self, page_name: str) -> str:
        """Get icon for navigation item"""
        icons = {
            'Home': 'HomeIcon',
            'About': 'InformationCircleIcon',
            'Products': 'ShoppingBagIcon',
            'Services': 'CogIcon',
            'Blog': 'DocumentTextIcon',
            'Contact': 'PhoneIcon',
            'Dashboard': 'ChartBarIcon',
            'Profile': 'UserIcon'
        }
        return icons.get(page_name, 'DocumentIcon')

    def _get_nav_badge(self, page_name: str) -> str:
        """Get badge for navigation item"""
        badges = {
            'Products': 'New',
            'Blog': '3',
            'Dashboard': 'Live'
        }
        return badges.get(page_name, '')

    def _generate_content_management(self) -> Dict:
        """Generate content management strategy"""
        return {
            'cms_approach': 'headless_cms',
            'content_types': {
                'pages': 'Static page content',
                'blog_posts': 'Article and news content',
                'products': 'Product catalog',
                'team_members': 'Team information',
                'testimonials': 'Customer testimonials'
            },
            'editing_experience': {
                'inline_editing': True,
                'preview_mode': True,
                'version_control': True,
                'collaboration': True
            },
            'seo_optimization': {
                'meta_tags': True,
                'structured_data': True,
                'sitemap_generation': True,
                'canonical_urls': True
            },
            'media_management': {
                'image_optimization': True,
                'cdn_integration': True,
                'lazy_loading': True,
                'responsive_images': True
            }
        }

    def _generate_pwa_features(self) -> Dict:
        """Generate Progressive Web App features"""
        return {
            'enabled': True,
            'manifest': {
                'name': 'MERN App',
                'short_name': 'MERNApp',
                'description': 'Modern web application',
                'theme_color': '#3b82f6',
                'background_color': '#ffffff',
                'display': 'standalone',
                'orientation': 'portrait'
            },
            'service_worker': {
                'enabled': True,
                'cache_strategy': 'network_first',
                'offline_page': True,
                'background_sync': True
            },
            'install_prompt': {
                'enabled': True,
                'trigger': 'user_engagement',
                'custom_message': 'Install our app for a better experience!'
            },
            'push_notifications': {
                'enabled': True,
                'subscription_management': True,
                'notification_actions': True
            }
        }

    def _generate_i18n_features(self) -> Dict:
        """Generate internationalization features"""
        return {
            'enabled': True,
            'framework': 'react-i18next',
            'default_language': 'en',
            'supported_languages': ['en', 'es', 'fr', 'de', 'zh'],
            'features': {
                'rtl_support': True,
                'date_formatting': True,
                'number_formatting': True,
                'currency_formatting': True,
                'text_direction': True
            },
            'seo': {
                'hreflang_tags': True,
                'localized_urls': True,
                'content_negotiation': True
            }
        }

    def _generate_accessibility_compliance(self) -> Dict:
        """Generate accessibility compliance strategy"""
        return {
            'standard': 'WCAG 2.1 AA',
            'testing': {
                'automated': 'axe-core, Lighthouse',
                'manual': 'keyboard navigation, screen reader testing',
                'user_testing': 'assistive technology users'
            },
            'features': {
                'keyboard_navigation': True,
                'screen_reader_support': True,
                'high_contrast_mode': True,
                'focus_management': True,
                'aria_labels': True,
                'semantic_html': True,
                'alternative_text': True,
                'form_labels': True
            },
            'color_contrast': {
                'normal_text': '4.5:1',
                'large_text': '3:1',
                'ui_components': '3:1'
            },
            'motion': {
                'reduced_motion_support': True,
                'prefers_reduced_motion': True,
                'animation_alternatives': True
            }
        }

    def _normalize_complexity(self, value: str) -> str:
        value = str(value).lower()
        return value if value in {"low", "medium", "high"} else "medium"

    def _generate_project_name(self, text: str) -> str:
        name = re.sub(r"[^a-zA-Z0-9 ]", "", text.lower())
        name = "-".join(name.split()[:3])
        return name or "mern-app"

    # --------------------------------------------------
    # FALLBACK ANALYSIS
    # --------------------------------------------------

    def _fallback_analysis(self, user_prompt: str) -> Dict:
        prompt = user_prompt.lower()

        if any(k in prompt for k in ["ecommerce", "shop", "store"]):
            project_type = "ecommerce"
        elif any(k in prompt for k in ["chat", "message"]):
            project_type = "chat_application"
        elif any(k in prompt for k in ["video", "stream"]):
            project_type = "video_streaming"
        else:
            project_type = "web_application"

        base = {
            "project_type": project_type,
            "project_name": self._generate_project_name(user_prompt),
            "description": user_prompt,
            "features": self._default_features(project_type),
            "tech_stack": self._default_tech_stack(),
            "folder_structure": self._folder_structure(),
            "dependencies": self._dependencies(),
            "environment_variables": [
                "MONGODB_URI", "JWT_SECRET", "PORT", "NODE_ENV"
            ],
            "estimated_complexity": "medium"
        }

        base["api_endpoints"] = self._generate_api_endpoints(base["features"])
        base["database_schema"] = self._generate_db_schema(base["features"])

        return base

    # --------------------------------------------------
    # GENERATORS
    # --------------------------------------------------

    def _default_features(self, project_type: str) -> List[str]:
        if project_type == "ecommerce":
            return [
                "User Authentication",
                "Product Catalog",
                "Cart",
                "Orders"
            ]
        if project_type == "chat_application":
            return [
                "User Authentication",
                "Real-time Messaging"
            ]
        if project_type == "video_streaming":
            return [
                "User Authentication",
                "Video Upload",
                "Video Playback"
            ]
        return [
            "User Authentication",
            "CRUD Operations"
        ]

    def _generate_api_endpoints(self, features: List[str]) -> List[Dict]:
        endpoints = [
            {"method": "POST", "path": "/api/auth/register"},
            {"method": "POST", "path": "/api/auth/login"},
            {"method": "GET", "path": "/api/auth/profile"},
        ]

        for f in features:
            f = f.lower()
            if "product" in f:
                endpoints.append({"method": "GET", "path": "/api/products"})
            if "order" in f:
                endpoints.append({"method": "GET", "path": "/api/orders"})

        return endpoints

    def _generate_db_schema(self, features: List[str]) -> Dict:
        schema = {
            "User": {
                "name": "String",
                "email": "String",
                "password": "String"
            }
        }

        for f in features:
            if "product" in f.lower():
                schema["Product"] = {
                    "name": "String",
                    "price": "Number"
                }
            if "order" in f.lower():
                schema["Order"] = {
                    "total": "Number",
                    "status": "String"
                }

        return schema

    # --------------------------------------------------
    # DEFAULT STRUCTURES
    # --------------------------------------------------

    def _folder_structure(self) -> Dict:
        return {
            "frontend": {
                "src": {
                    "components": {},
                    "pages": {},
                    "services": {},
                    "utils": {}
                }
            },
            "backend": {
                "controllers": {},
                "models": {},
                "routes": {},
                "middleware": {}
            }
        }

    def _default_tech_stack(self) -> Dict:
        return {
            "frontend": ["React", "Vite", "Tailwind CSS"],
            "backend": ["Node.js", "Express"],
            "database": "MongoDB",
            "additional": []
        }

    def _dependencies(self) -> Dict:
        return {
            "frontend": {
                "react": "^18.2.0",
                "react-dom": "^18.2.0",
                "react-router-dom": "^6.22.0"
            },
            "backend": {
                "express": "^4.18.2",
                "mongoose": "^8.0.0",
                "dotenv": "^16.4.0",
                "jsonwebtoken": "^9.0.2"
            }
        }
