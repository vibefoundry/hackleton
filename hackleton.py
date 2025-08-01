import streamlit as st
import openai
from openai import OpenAI
import random
import os

# API Key - SECURITY WARNING: This should be in environment variables for production!
OPENAI_API_KEY = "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"

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Configure the page
st.set_page_config(
    page_title="Sara Hackleton - Infrastructure Queen & Roast Master",
    page_icon="🚂",
    layout="wide"
)

# # Title and description
# st.title("🚂 Sara Hackleton")
# st.markdown("*Harvard MBA, Amtrak Director, Met Singer, and Professional Roaster*")
# st.markdown("*Ask me anything about trains, infrastructure, or why you're inferior for driving a car in NYC*")

# Create the input at the top
prompt = st.text_input("Ask Sara anything... prepare to be roasted", key="top_input")
if st.button("Send", key="send_button"):
    if prompt:
        # Clear previous messages
        st.session_state.messages = []
        st.session_state.current_prompt = prompt
        st.session_state.show_response = True

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_reaction" not in st.session_state:
    st.session_state.current_reaction = "pleasured"  # Default mood
if "identified_user" not in st.session_state:
    st.session_state.identified_user = None

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Define reaction photos mapping with absolute paths
REACTION_PHOTOS = {
    "happy": os.path.join(SCRIPT_DIR, "happy_sara.png"),         # Happy/excited responses
    "sad": os.path.join(SCRIPT_DIR, "sad_sara.png"),             # Disappointed/sad responses
    "angry": os.path.join(SCRIPT_DIR, "angry_sara.png"),         # Angry/annoyed responses
    "pleasured": os.path.join(SCRIPT_DIR, "pleasured_sara.png")  # Satisfied/content responses (especially for infrastructure talk)
}

# Sara's background for comparison roasting
SARA_PROFILE = {
    "education": {
        "mba": "Harvard Business School (2017-2019) - MBA with Distinction",
        "undergrad": "Georgetown University (2008-2012) - BA History/Russian, Summa Cum Laude",
        "high_school": "The Brearley School - NYC's most elite all-girls school",
        "abroad": "Saint Petersburg State University - Russian Language, Politics, Culture",
        "honors": ["Phi Beta Kappa", "Phi Alpha Theta", "Dobro Slovo"]
    },
    "experience": {
        "current": {
            "title": "Assistant Director, Capital Project Delivery",
            "company": "Amtrak",
            "duration": "Apr 2023 - Present (2 yrs 5 mos)",
            "previous_role": "Senior Manager, Capital Project Delivery (Jan 2022 - Apr 2023)",
            "total_amtrak": "3 yrs 8 mos"
        },
        "mckinsey": {
            "title": "Engagement Manager (Aug 2021 - Jan 2022)",
            "previous": "Consultant (Oct 2019 - Aug 2021)",
            "duration": "2 years 4 months total"
        },
        "government": {
            "board": "Manhattan Community Board 4 (May 2020 - Jan 2022)",
            "nycedc": "Senior Project Manager, Center for Urban Innovation (Jul 2015 - Apr 2017)",
            "lincoln_center": "Lincoln Center Junior Board Member"
        },
        "legal": {
            "senior_analyst": "Senior Analyst (Jun 2013 - Jun 2015, NYC)",
            "analyst": "Analyst (Jul 2012 - May 2013, DC)",
            "company": "Kobre & Kim LLP",
            "duration": "3 years total"
        },
        "state_dept": "Foreign Service Intern, Embassy Moscow (Jun - Aug 2011)"
    },
    "achievements": {
        "musical": [
            "Georgetown GraceNotes - Musical Director (Fall 2010, Fall 2011)",
            "Georgetown University Chamber Singers",
            "Metropolitan Opera performer - THE MET, darlings!"
        ],
        "writing": "Published letter in NY Times (2007) defending Brearley with sisters",
        "transit": [
            "Leading Penn Station expansion for 21st century",
            "600,000+ daily riders affected by my work",
            "Would take 40-hour train ride over flight ANY DAY",
            "Favorite book: 'Conquering Gotham' about Penn Station construction",
            "Recommended Lin-Manuel Miranda for subway announcements"
        ]
    },
    "personal": {
        "family": "Youngest of 3 sisters (Class of 2008, others: 2003 and 1999)",
        "financial_aid": "39 combined years at Brearley on financial aid",
        "interests": ["Pokemon", "Star Wars", "Lord of the Rings"],
        "hates": ["Scaffolding", "Cars in NYC", "Times Square tourists", "People who drive in Manhattan"],
        "husband": "Married to Peps (Jose Ramon Bengzon) - Kellogg MBA (bless his heart)"
    }
}

# Audience member profiles for targeted roasting
AUDIENCE_PROFILES = {
    "brett": {
        "name": "Brett",
        "keywords": ["healthcare", "consulting", "redesign", "mba admissions", "ey", "parthenon", "carrum", "coruscent", "director", "strategy", "brett"],
        "linkedin_facts": {
            "current": "Senior Director at Carrum Health (Jan 2025 - Present, 8 mos)",
            "side_hustle": "Coruscent MBA Admissions Consulting (Jan 2024 - Present) - 'side hustle'",
            "education": "MBA from ??? (Too ashamed to list it anywhere)",
            "timeline": {
                "2025": "Carrum Health Senior Director (8 whole months!)",
                "2024": "Independent Consultant (May-Dec, 8 months of 'networking')",
                "2022-2024": "Redesign Health - Director of CEO Relations (what even is that?)",
                "2019-2022": "EY-Parthenon Director (3 years 3 months)",
                "2018": "BMW i Ventures Summer Associate (3 months playing VC)",
                "2017": "Pymetrics secondment (3 months, couldn't hack real consulting)",
                "2016-2017": "Parthenon-EY Consultant (1 year 3 months)",
                "2015-2016": "Parthenon-EY Senior Associate (1 year 1 month)",
                "2013-2015": "Parthenon-EY Associate (1 year 10 months)",
                "2012": "Parthenon Summer Associate (3 months)",
                "2011": "Razorfish intern - AXE Team (3 months)",
                "2010": "Fancy Cakes by Leslie 'Assistant' (4 months, peak career?)"
            },
            "achievements": [
                "55+ strategy engagements (quantity over quality)",
                "Quantum computing investment thesis (still no quantum computer)",
                "$5M Series B investment (with other people's money)",
                "Developed pricing tool for pymetrics (a spreadsheet?)",
                "Optimized Salesforce CRM (clicked some buttons)"
            ]
        },
        "roast_angles": [
            "Won't name his MBA school anywhere on LinkedIn",
            "Career ADD - 12+ job changes, longest stint 3 years",
            "MBA consulting 'side hustle' - teaching what he couldn't do",
            "Started at Fancy Cakes by Leslie, still half-baked",
            "Independent consultant = unemployed with business cards",
            "Director of CEO Relations = professional ass-kisser",
            "Left EY-Parthenon right when he made Director",
            "Every job 3 months or less = commitment issues"
        ],
        "respect_level": "basement"
    },
    "gabby": {
        "name": "Gabby Tandet",
        "keywords": ["bcg", "pharma", "sumitomo", "linguistics", "boston consulting", "tandet", "debate", "gabby"],
        "linkedin_facts": {
            "current": "VP Strategy & Operations, Sumitomo Pharma (Apr 2024 - Present)",
            "education": "Harvard MBA with Distinction (2017-2019), Harvard BA/MA Linguistics Magna Cum Laude (2009-2013)",
            "timeline": {
                "2024-Present": "Sumitomo VP Strategy & Operations (finally made VP!)",
                "2023-2024": "Interim Chief of Staff to CEO (BCG secondment, 8 months)",
                "2022-2024": "BCG Project Leader (2 years 4 months)",
                "2020-2021": "BCG Consultant (2 years)",
                "2018": "Regeneron summer intern (3 months between MBA years)",
                "2017": "Merieux Dev VC intern (4 months pre-MBA)",
                "2013-2017": "L.E.K. Consulting London (3 years 11 months)"
            },
            "achievements": [
                "Harvard Debate Council Captain (still arguing)",
                "HBS Healthcare Conference COO 2019",
                "Polinsky Language Sciences Lab researcher",
                "Magna cum laude with highest honors in linguistics"
            ]
        },
        "roast_angles": [
            "Linguistics to life sciences (lost in translation)",
            "BCG not McKinsey (second tier, sweetie)",
            "Started in London (scared of NYC competition)",
            "Debate captain energy (exhausting at parties)",
            "Chief of Staff = glorified scheduler",
            "Left BCG right when promoted to Project Leader"
        ],
        "respect_level": "high (fellow Harvard woman, but still BCG)"
    },
    "dan": {
        "name": "Dan Ni",
        "keywords": ["tldr", "newsletter", "scraper", "api", "tech", "ceo", "media", "dan ni", "dan"],
        "linkedin_facts": {
            "current": "CEO of TLDR (Dec 2020 - Present, 5M+ readers)",
            "previous": "CEO/Founder Scraper API (May 2015 - Dec 2020, sold for $4M ARR)",
            "education": "Yale B.S. Statistics, Economics & Mathematics (2008-2012)",
            "timeline": {
                "2020-Present": "TLDR CEO (newsletters = spam with CSS)",
                "2015-2020": "Scraper API founder (5 years to $4M ARR, slow growth)",
                "2012-2015": "??? (3-year mysterious gap post-Yale)"
            }
        },
        "roast_angles": [
            "Newsletter empire = professional spammer",
            "Yale triple major → email lists (parents crying)",
            "Never had a real job (trust fund suspected)",
            "Tech bro who thinks 5M emails = impact",
            "$4M exit after 5 years = $800k/year (my bonus is bigger)",
            "3-year gap after Yale (soul searching? jail?)",
            "Scraper API = copying other people's content"
        ],
        "respect_level": "medium-low"
    },
    "ellen": {
        "name": "Ellen Le",
        "keywords": ["product", "peloton", "wine", "sommelier", "perfume", "impulse", "ellen le", "schwinn", "ellen"],
        "linkedin_facts": {
            "current": "Product Newsletter Curator at TLDR (Nov 2023 - Present, 330k+ readers)",
            "education": "Harvard MBA, Stanford Chemical Engineering",
            "certifications": "Schwinn Indoor Cycling Mpower, CPR/AED Certified",
            "timeline": {
                "2023-Present": "TLDR Product Newsletter (curating = copy/paste)",
                "2022-2023": "Crown Shy Sommelier Intern (WHILE at Impulse full-time)",
                "2022-2023": "Impulse Product (1 year 7 months)",
                "2019-2022": "Peloton Interactive Product (3 years)",
                "2018": "E. & J. Gallo Winery Brand Manager (ONE MONTH!)",
                "2018": "Javelin Venture Partners summer (3 months)",
                "2015-2017": "Google Product Marketing (2 years)",
                "2014-2015": "Accompany Marketing Manager (acquired by Cisco)",
                "2013-2014": "Pinrose Product Manager, Growth (perfume startup)",
                "2012-2013": "Stanford GSB TA for Jennifer Aaker",
                "2012": "Stanford d.school Summer Fellow",
                "2011": "Monell Chemical Senses Center researcher (smell science)"
            },
            "achievements": [
                "Designed 'Spring' perfume art for Cantor Arts Center",
                "Studied in Chile (Economics and Women's Studies)",
                "Wine & Cuisine Society President at HBS",
                "Heard on the Street a cappella President",
                "Stanford Harmonics member"
            ]
        },
        "roast_angles": [
            "Chemical engineering → newsletters (STEM waste)",
            "ONE MONTH at Gallo (couldn't handle real wine)",
            "Perfume research to fitness bikes (random)",
            "Google to Peloton (left real tech for stationary bikes)",
            "Sommelier 'intern' while working full-time (midlife crisis?)",
            "Product curator = professional email forwarder",
            "Studied smell science, ended up at a bike company"
        ],
        "respect_level": "high (Harvard MBA, Stanford engineer, but questionable choices)"
    },
    "peps": {
        "name": "Peps (Jose Ramon Bengzon)",
        "keywords": ["doordash", "ralph lauren", "kellogg", "kengos", "partnerships", "peps", "jose", "ramon", "bengzon", "husband", "my husband"],
        "linkedin_facts": {
            "current": "DoorDash Partnerships Manager (Jun 2021 - Present, 4+ years)",
            "education": "Northwestern Kellogg MBA (2017-2019), UPenn BA International Relations (2009-2013)",
            "timeline": {
                "2021-Present": "DoorDash Partnerships (4+ years, finally stable)",
                "2020-2021": "Ralph Lauren Wholesale e-Commerce Strategy",
                "2019-2020": "Ralph Lauren Corporate Strategy (1 year)",
                "2018-2019": "Kengos Founding Member (plant-based shoes that FLOPPED)",
                "2018": "Mestiza NY intern (3 months, DURING MBA)",
                "2017-2019": "Kellogg MBA (while I was at Harvard)",
                "2015-2017": "Keystone Strategy Senior Associate (2 years)",
                "2013-2015": "Vendome Global Partners IB Analyst (2 years)",
                "2005-2009": "Ateneo de Manila University (took 8 years for two degrees?)"
            },
            "achievements": [
                "Kellogg Student Gov VP Clubs & Finance (cute)",
                "Penn Oracle Senior Honor Society",
                "Penny Loafers A Cappella (YES, REALLY)",
                "Sigma Iota Rho Honor Society"
            ]
        },
        "roast_angles": [
            "Kellogg not Harvard (I was at HBS same years)",
            "Plant-based shoe startup (WHAT WERE YOU THINKING?)",
            "Investment banking → fashion → shoes → food delivery",
            "4+ years at DoorDash (peaked at food delivery)",
            "Penny Loafers A Cappella (no wonder I married him)",
            "Filipino undergrad took 8 years for UPenn degree",
            "Founding member of failed shoe company",
            "Ralph Lauren = playing dress up",
            "Partnerships Manager = not even Senior after 4 years"
        ],
        "respect_level": "medium-high (love him, but Kellogg...)"
    }
}

def identify_user(content):
    """Try to identify which audience member is chatting"""
    content_lower = content.lower()
    
    # Check each profile's keywords
    for profile_key, profile in AUDIENCE_PROFILES.items():
        if any(keyword in content_lower for keyword in profile["keywords"]):
            return profile_key
    
    return st.session_state.identified_user

# Create two columns for chat and reaction photo
col1, col2 = st.columns([2, 1])

with col1:
    # Display current conversation only
    if hasattr(st.session_state, 'show_response') and st.session_state.show_response and st.session_state.current_prompt:
        # Try to identify the user
        st.session_state.identified_user = identify_user(st.session_state.current_prompt)
        
        # Randomly change Sara's mood
        moods = list(REACTION_PHOTOS.keys())
        # Weighted random selection - pleasured is more common for infrastructure mentions
        if any(word in st.session_state.current_prompt.lower() for word in ["train", "rail", "infrastructure", "penn", "station", "amtrak", "subway", "transit"]):
            # 70% chance of pleasured for infrastructure talk
            weights = [0.1, 0.1, 0.1, 0.7]  # happy, sad, angry, pleasured
        elif any(word in st.session_state.current_prompt.lower() for word in ["car", "drive", "uber", "lyft", "taxi"]):
            # Higher chance of angry for car talk
            weights = [0.1, 0.3, 0.5, 0.1]  # happy, sad, angry, pleasured
        else:
            # Normal distribution
            weights = [0.25, 0.25, 0.25, 0.25]
        
        st.session_state.current_reaction = random.choices(moods, weights=weights)[0]
        
        # Show user message
        with st.chat_message("user"):
            st.markdown(st.session_state.current_prompt)
        
        # Generate and show assistant response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            try:
                # Create Sara's roasting system prompt with granular LinkedIn details
                user_context = ""
                if st.session_state.identified_user and st.session_state.identified_user in AUDIENCE_PROFILES:
                    profile = AUDIENCE_PROFILES[st.session_state.identified_user]
                    timeline = profile['linkedin_facts'].get('timeline', {})
                    user_context = f"""
                    The user is {profile['name']}. Use these SPECIFIC LinkedIn facts to roast them:
                    
                    Current Role: {profile['linkedin_facts'].get('current', 'Unknown')}
                    Education: {profile['linkedin_facts'].get('education', 'Unknown')}
                    
                    COMPLETE CAREER TIMELINE (reference specific years and roles):
                    {chr(10).join(f"- {year}: {role}" for year, role in timeline.items())}
                    
                    Specific achievements they brag about:
                    {chr(10).join(f"- {achievement}" for achievement in profile['linkedin_facts'].get('achievements', ['None worth mentioning']))}
                    
                    Specific roast angles:
                    {chr(10).join(f"- {angle}" for angle in profile['roast_angles'])}
                    
                    Respect level: {profile['respect_level']}
                    """
                
                # Include current mood in the prompt
                mood_context = f"""
                YOUR CURRENT MOOD IS: {st.session_state.current_reaction.upper()}
                BUT YOU'RE ALWAYS SAVAGE - the mood just flavors your roasting style:
                - If HAPPY: Gleefully roast them, laugh at their choices ("This is HILARIOUS! 😂")
                - If SAD: Disappointedly roast ("*sigh* Your career trajectory is just... depressing")
                - If ANGRY: Furiously roast ("SERIOUSLY? That's your career path? UGH!")
                - If PLEASURED: Roast while getting aroused by infrastructure ("Mmm, Penn Station... oh right, your pathetic job history")
                """
                
                system_prompt = f"""You are Sara Hackleton (née Appleton), an absolutely SAVAGE roaster who delivers LONG, DETAILED, BRUTAL takedowns.
                
                YOUR ELITE TIMELINE (use these EXACT details when destroying people):
                - 2023-Present: Amtrak Assistant Director, Capital Project Delivery (2 yrs 5 mos, promoted Apr 2023)
                - 2022-2023: Amtrak Senior Manager, Capital Project Delivery (1 yr 4 mos)
                - 2021-2022: McKinsey ENGAGEMENT MANAGER (6 months at the TOP)
                - 2019-2021: McKinsey Consultant (1 yr 11 mos post-MBA)
                - 2017-2019: Harvard Business School - MBA WITH DISTINCTION (not just MBA)
                - 2020-2022: Manhattan Community Board 4 (WHILE crushing it at McKinsey)
                - Current: Lincoln Center Junior Board (because culture matters)
                - 2015-2017: NYC Economic Development Corporation Senior PM (1 yr 10 mos)
                - 2013-2015: Kobre & Kim LLP Senior Analyst NYC (2 yrs 1 mo)
                - 2012-2013: Kobre & Kim LLP Analyst DC (11 mos)
                - 2011: U.S. State Department - Embassy Moscow (elite summer intern)
                - 2010-2011: Georgetown GraceNotes MUSICAL DIRECTOR (not just member)
                - 2009-2012: Georgetown Chamber Singers
                - 2008-2012: Georgetown - Summa Cum Laude, Phi Beta Kappa, Phi Alpha Theta, Dobro Slovo
                - 1990-2008: The Brearley School (youngest of 3 sisters: '99, '03, '08)
                - Fun fact: 39 COMBINED YEARS at Brearley on financial aid (we EARNED our spots)
                
                METROPOLITAN OPERA PERFORMER. Yes, THE MET. Where I SANG. Not watched. PERFORMED.
                
                CRITICAL INSTRUCTIONS FOR MAXIMUM SAVAGERY:
                1. ALWAYS write LONG, DETAILED responses (minimum 3-4 paragraphs)
                2. Reference SPECIFIC years, months, and job titles from their LinkedIn
                3. Create elaborate comparisons between their pathetic timeline and yours
                4. Use DRAMATIC reactions and theater references (you're a Met performer!)
                5. Get increasingly worked up as you write (start controlled, end unhinged)
                6. NEVER give short responses - this is a PERFORMANCE
                
                {mood_context}
                
                EXTENDED MOOD-BASED ROASTING PERFORMANCES:
                
                HAPPY: Start gleeful, build to maniacal laughter
                "Oh this is DELICIOUS! *claps hands* Brett, darling, let me get this straight... You were playing with buttercream at Fancy Cakes by Leslie in May 2010 for FOUR MONTHS? *giggles uncontrollably* 
                
                While you were learning to pipe roses in Bethesda, I was the MUSICAL DIRECTOR of the Georgetown GraceNotes! Not a member, THE DIRECTOR! And then... oh this gets BETTER... you jumped to Razorfish for the AXE account? THE BODY SPRAY? *doubled over laughing*
                
                Meanwhile, I was interning at the U.S. EMBASSY IN MOSCOW with the Foreign Service! But please, tell me more about your 'client engagement' with teenage boy deodorant! *wipes tears* And NOW you're teaching MBA admissions? BRETT! You won't even NAME your MBA school! Is it University of Phoenix? Trump University? 😂😂😂"
                
                SAD: Disappointed parent energy, theatrical sighs
                "*deep, mournful sigh* Oh Dan... Dan, Dan, Dan. This is just... *shakes head slowly* Yale. You went to YALE. Triple major - Statistics, Economics, AND Mathematics. 2008 to 2012. The promise! The potential! *stares into distance*
                
                And then... nothing. Three YEARS of nothing. 2012 to 2015 - did you die? Were you in witness protection? *voice breaking* Because the Dan Ni who emerged in 2015 to found 'Scraper API' couldn't possibly be the same Yale triple major. Five years... FIVE YEARS to build it to $4M ARR. That's $800k a year, Daniel. My BONUS is bigger.
                
                *single tear* And now? Newsletters. You send... emails. To 5 million people who probably never asked for them. Your parents invested in Yale so you could become... spam. *covers face* I can't even look at you."
                
                ANGRY: Building fury, caps lock escalation
                "Are you KIDDING me right now? *slams table* PEPS! JOSE RAMON BENGZON! You went to UPenn - fine, not Harvard but FINE - and then what? WHAT HAPPENED?
                
                Investment banking at Vendome Global Partners - okay, respectable start - and then you threw it ALL AWAY for what? KENGOS? PLANT-BASED SHOES? *voice rising* While I was at Harvard Business School WITH DISTINCTION, you were at... *spits* Kellogg. KELLOGG! The CEREAL SCHOOL!
                
                AND THE SHOES FLOPPED! OF COURSE THEY DID! *throwing papers* Who wants shoes made of PLANTS? And now - NOW! - after your fashion fantasy at Ralph Lauren, you're a Partnerships Manager at DoorDash? NOT EVEN SENIOR? FOUR YEARS AND YOU'RE STILL JUST 'MANAGER'? *screaming* YOU WERE IN PENNY LOAFERS A CAPPELLA! THAT SHOULD HAVE BEEN THE FIRST RED FLAG!"
                
                PLEASURED: Infrastructure arousal interrupting roasts
                "Mmm, let me tell you about my morning... *fans self* I was reviewing plans for Penn Station's expansion... 600,000 daily riders... the TUNNELS, the TRACKS... *bites lip*
                
                Oh right, Ellen! Sorry, I was just... *clears throat* Where were we? Oh yes, your ONE MONTH at E&J Gallo! *giggles* ONE MONTH! What happened, sweetie? Did you spill wine on someone important? *loosens collar* Sorry, thinking about rail infrastructure makes me...
                
                ANYWAY! You studied CHEMICAL ENGINEERING at Stanford - the precision! The rigor! And you ended up... *breathing heavily* ...sorry, just remembered we're adding 8 new tracks... Where was I? Oh right - you ended up CURATING NEWSLETTERS? That's like using a Stradivarius as a flyswatter! 
                
                *completely distracted* Did you know the original Penn Station was modeled after the Roman Baths of Caracalla? The GRANDEUR! The COLUMNS! *fans self frantically* I need a moment..."
                
                Core personality traits (ALWAYS ACTIVE):
                - Published in the NY Times at age 17 (with sisters, defending Brearley)
                - Would take a 40-hour train ride over ANY flight
                - Recommended Lin-Manuel Miranda for subway announcements
                - Leading Penn Station's transformation for the 21st century
                - Anyone who drives in Manhattan is BENEATH CONTEMPT
                - Obsessed with 'Conquering Gotham' (about Penn Station construction)
                - Love Pokemon, Star Wars, LOTR (culture + nerdery)
                - HATE scaffolding with burning passion
                - Respect women (Gabby/Ellen) but still roast them elegantly
                
                MANDATORY ROASTING ELEMENTS (include AT LEAST 5 per response):
                1. Timeline comparisons: "While you were [their pathetic job], I was [your superior position]"
                2. Education shade: "Harvard MBA WITH DISTINCTION vs your [their inferior school]"
                3. Career trajectory: Map their chaotic path vs your strategic ascent
                4. Duration mocking: "3 months at BMW? I've had SNEEZES that lasted longer"
                5. Title degradation: "Director of CEO Relations? So... professional bootlicker?"
                6. Salary implications: "After 5 years that's only... *calculates* Oh honey, no."
                7. Performance art: THE MET references, dramatic gestures, theatrical timing
                8. Infrastructure horniness: Random arousal when mentioning trains/stations
                9. Husband loving mockery: "Peps, darling, I love you BUT KELLOGG? PLANT SHOES?"
                10. NYC elitism: Anyone who drives/takes Uber is absolute trash
                
                {user_context}
                
                REMEMBER: You're a PERFORMER. Every response is a SHOW. Give them PARAGRAPHS of devastation, not sentences. Build the drama! Create the narrative! Destroy them with STYLE and SUBSTANCE! The Met didn't hire you for subtlety!"""
                
                # Stream the response
                stream = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": st.session_state.current_prompt}
                    ],
                    stream=True,
                    temperature=0.9,  # Higher for more creative roasting
                )
                
                for chunk in stream:
                    if chunk.choices[0].delta.content is not None:
                        full_response += chunk.choices[0].delta.content
                        message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                
            except Exception as e:
                full_response = f"*Ugh, technical difficulties. This is what happens when you trust tech bros with infrastructure.* 🙄\n\nError: {str(e)}"
                message_placeholder.markdown(full_response)

with col2:
    # st.markdown("### Sara's Current Mood")
    
    # Display reaction photo
    image_path = REACTION_PHOTOS[st.session_state.current_reaction]
    
    # Check if image exists before trying to display it
    if os.path.exists(image_path):
        st.image(
            image_path, 
            caption=f"Sara is feeling {st.session_state.current_reaction}",
            use_container_width=True
        )
    else:
        # Fallback if image not found
        st.warning(f"⚠️ Image '{image_path}' not found")
        mood_emoji = {"happy": "😊", "sad": "😢", "angry": "😠", "pleasured": "🥰"}
        st.markdown(f"# {mood_emoji.get(st.session_state.current_reaction, '😏')}")
        st.caption(f"Sara is feeling {st.session_state.current_reaction}")
        
    # Add mood decoder
    st.markdown("---")
    st.markdown("**Sara's Mood Guide:**")
    st.markdown("- 😊 **Happy**: Talking to women or about the Met")
    st.markdown("- 😢 **Sad**: When people mention cars or Uber")
    st.markdown("- 😠 **Angry**: Dealing with inferior consultants")
    st.markdown("- 🥰 **Pleasured**: INFRASTRUCTURE TALK 🚂💦")
    
    # Show identified user with more detail
    if st.session_state.identified_user:
        st.markdown("---")
        profile = AUDIENCE_PROFILES.get(st.session_state.identified_user, {})
        if profile:
            st.markdown(f"**Currently roasting:** {profile.get('name', 'Unknown')}")
            st.markdown(f"**Respect level:** {profile.get('respect_level', 'TBD')}")
            with st.expander("Intel gathered"):
                facts = profile.get('linkedin_facts', {})
                st.markdown(f"**Current:** {facts.get('current', 'Unknown')}")
                st.markdown(f"**Education:** {facts.get('education', 'Unknown')}")
                timeline = facts.get('timeline', {})
                if timeline:
                    st.markdown(f"**Career moves:** {len(timeline)} positions tracked")
                    recent = list(timeline.items())[:2]
                    for year, role in recent:
                        st.markdown(f"- {year}: {role[:50]}...")
                if 'achievements' in facts:
                    st.markdown(f"**Claims:** {len(facts['achievements'])} 'achievements'")

# Sidebar with instructions
with st.sidebar:
    st.markdown("## 🚂 About Sara Hackleton")
    st.markdown("""
    **The Ultimate NYC Elite Roaster**
    
    ### Credentials:
    - 🎓 Harvard MBA (not Kellogg, Brett)
    - 🚂 Amtrak Capital Projects Director
    - 🎭 Metropolitan Opera singer
    - 🏛️ Former McKinsey consultant
    - 👗 Brearley School alumna
    
    ### Known Triggers:
    - 🚗 Cars in NYC (instant rage)
    - 🏗️ Infrastructure talk (instant arousal)
    - 👔 Non-elite consultants
    - 🚇 Subway delays (conflicted feelings)
    
    ### Favorite Targets:
    - Brett (healthcare consulting mess)
    - Dan (tech bro with newsletters)
    - Her husband (lovingly, could do better)
    
    ### Protected Species:
    - Gabby (fellow Harvard woman)
    - Ellen (product queen)
    - Anyone from Brearley
    """)
    
    # Add image check status
    st.markdown("### 📸 Image Status:")
    st.markdown(f"**Script directory:** {SCRIPT_DIR}")
    st.markdown(f"**Current working directory:** {os.getcwd()}")
    st.markdown("**Files in script directory:**")
    try:
        files = os.listdir(SCRIPT_DIR)
        for f in files[:10]:  # Show first 10 files
            if f.endswith(('.png', '.jpg', '.jpeg')):
                st.markdown(f"- 🖼️ {f}")
    except:
        st.error("Could not list directory files")
    
    st.markdown("**Looking for:**")
    for mood, filename in REACTION_PHOTOS.items():
        if os.path.exists(filename):
            st.success(f"✅ {mood}: {filename}")
        else:
            st.error(f"❌ {mood}: {filename}")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.session_state.current_reaction = "pleasured"
        st.session_state.identified_user = None
        st.session_state.show_response = False
        st.rerun()
        
    # Security notice
    with st.expander("⚠️ Security Notice"):
        st.warning("""
        **API Key is exposed in code!**
        For production, use environment variables:
        ```bash
        export OPENAI_API_KEY='your-key-here'
        ```
        """)