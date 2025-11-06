types = [
    {
        "archetype": "The Seeker",
        "symbol": "🔥",
        "element": "Fire",
        "description": "Passionate, curious, and wired for transformation. The Seeker lives for purpose, thrives on challenge, and burns out fast without rhythm and recovery.",
        "code": "D+R+S-A+",
        "tagline": "Chasing the spark that makes existence feel electric.",
        "neuro_profile": ["DRD4-7R", "DRD2-A1", "COMT-Val/Val", "MAOA-L", "BDNF-Met"],
        "strengths": [
            "Driven by curiosity and meaning",
            "Highly adaptive and creative",
            "Charismatic and emotionally intelligent",
            "Thrives under pressure and novelty",
        ],
        "growth_edges": [
            "Addictive chasing of stimulation",
            "Emotional volatility under stress",
            "Difficulty sustaining routine or calm",
            "Post-achievement burnout",
        ],
        "ideal_environments": [
            "Mission-driven startups",
            "Creative science or neurotech projects",
            "Performance coaching or media creation",
            "High-autonomy, high-feedback roles",
        ],
    },
    {
        "archetype": "The Explorer",
        "symbol": "🌍",
        "element": "Air",
        "description": "Curious, open, and adventurous. The Explorer seeks experiences and discovery, thriving where innovation meets uncertainty.",
        "code": "D+R-S+A+",
        "tagline": "In motion, always.",
        "neuro_profile": ["DRD4-7R", "DRD2-A2", "COMT-Val/Val", "BDNF-Val"],
        "strengths": [
            "Resilient under stress",
            "Fast learner, adaptive thinker",
            "Natural communicator and connector",
            "Loves change and exploration",
        ],
        "growth_edges": [
            "Can lose focus without structure",
            "Gets bored with long-term detail work",
            "May undervalue rest or deep reflection",
        ],
        "ideal_environments": [
            "Startups, design labs, field research",
            "Innovation and media storytelling",
            "Entrepreneurial or travel-based work",
        ],
    },
    {
        "archetype": "The Strategist",
        "symbol": "🧱",
        "element": "Earth",
        "description": "Methodical, disciplined, and mastery-focused. The Strategist seeks depth, precision, and long-term excellence.",
        "code": "D-R-S+A-",
        "tagline": "Order in the chaos.",
        "neuro_profile": ["DRD4-normal", "DRD2-A2", "COMT-Met/Met", "BDNF-Val"],
        "strengths": [
            "Calm and precise under pressure",
            "Analytical and systems-oriented",
            "Patient and disciplined learner",
            "Values consistency and long-term growth",
        ],
        "growth_edges": [
            "Can resist change or novelty",
            "May appear rigid or emotionally distant",
            "Overthinks and delays action",
        ],
        "ideal_environments": [
            "Engineering, DevOps, finance, architecture",
            "Structured teams with clear goals",
            "Deep research or technical mastery",
        ],
    },
    {
        "archetype": "The Alchemist",
        "symbol": "💧",
        "element": "Water",
        "description": "Emotionally intelligent and creative. The Alchemist turns experience into art and pain into wisdom.",
        "code": "D-R+S-A+",
        "tagline": "Turning emotion into creation.",
        "neuro_profile": ["DRD4-normal", "DRD2-A1", "COMT-Met/Met", "BDNF-Met"],
        "strengths": [
            "Deeply empathetic and intuitive",
            "Creative across multiple mediums",
            "Self-aware and emotionally articulate",
            "Draws power from introspection",
        ],
        "growth_edges": [
            "Easily overwhelmed by emotion",
            "May avoid confrontation or structure",
            "Can romanticize struggle or chaos",
        ],
        "ideal_environments": [
            "Art, music, writing, psychology, therapy",
            "Collaborative but emotionally safe teams",
            "Roles that blend creativity with reflection",
        ],
    },
    {
        "archetype": "The Operator",
        "symbol": "⚙️",
        "element": "Metal",
        "description": "Grounded, disciplined, and reliable. The Operator finds fulfillment in structure, order, and practical execution.",
        "code": "D+R-S+A-",
        "tagline": "Discipline in action.",
        "neuro_profile": ["DRD4-4R", "DRD2-A2", "COMT-Val/Val", "MAOA-H"],
        "strengths": [
            "Highly dependable and organized",
            "Focused on efficiency and results",
            "Calm in emergencies",
            "Balances teams with steady energy",
        ],
        "growth_edges": [
            "Can become rigid or controlling",
            "May suppress emotional needs",
            "Resists taking creative risks",
        ],
        "ideal_environments": [
            "Project management, logistics, operations",
            "Military, engineering, crisis management",
            "Any system that rewards reliability",
        ],
    },
    {
        "archetype": "The Integrator",
        "symbol": "🌿",
        "element": "Wood",
        "description": "Balanced and connective. The Integrator bridges logic and emotion, people and systems.",
        "code": "D~R~S~A+",
        "tagline": "Bridging everything.",
        "neuro_profile": ["Balanced variants across DRD2, DRD4, COMT, BDNF"],
        "strengths": [
            "Strong communicator and mediator",
            "Understands multiple perspectives",
            "Supports others’ growth and cohesion",
            "Loves continuous learning",
        ],
        "growth_edges": [
            "Can lose self-definition by over-accommodating",
            "May avoid conflict",
            "Needs clear personal mission to stay inspired",
        ],
        "ideal_environments": [
            "Teaching, coaching, HR, UX research",
            "Cross-functional leadership or consulting",
            "Mentorship and people-focused roles",
        ],
    },
]

questions = {
    "drive": [
        {"text": "I get restless when life feels predictable.", "reverse": False},
        {
            "text": "I’d rather start new projects than maintain old ones.",
            "reverse": False,
        },
        {
            "text": "I often take spontaneous trips or make impulsive decisions.",
            "reverse": False,
        },
        {"text": "Routine makes me feel safe.", "reverse": True},
        {"text": "I need variety to stay motivated.", "reverse": False},
    ],
    "reward_sensitivity": [
        {
            "text": "After achieving a goal, I quickly start thinking about the next one.",
            "reverse": False,
        },
        {
            "text": "I find it hard to relax without some kind of stimulation.",
            "reverse": False,
        },
        {
            "text": "I can enjoy small pleasures without needing 'more'.",
            "reverse": True,
        },
        {"text": "I’m drawn to high-intensity experiences.", "reverse": False},
        {
            "text": "I often check my phone or notifications out of habit.",
            "reverse": False,
        },
    ],
    "stress_regulation": [
        {
            "text": "I perform better under pressure than when things are easy.",
            "reverse": False,
        },
        {"text": "I feel my emotions intensely.", "reverse": False},
        {"text": "Criticism lingers with me for days.", "reverse": False},
        {"text": "In a crisis, I stay composed.", "reverse": True},
        {
            "text": "I find it hard to switch off my thoughts after stressful days.",
            "reverse": False,
        },
    ],
    "adaptability": [
        {"text": "I learn new skills or software quickly.", "reverse": False},
        {"text": "I enjoy reinventing myself every few years.", "reverse": False},
        {"text": "Once I master something, I lose interest.", "reverse": False},
        {"text": "Sudden change throws me off.", "reverse": True},
        {"text": "I see failure as useful data, not defeat.", "reverse": False},
    ],
}
