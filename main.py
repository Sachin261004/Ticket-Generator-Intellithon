from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from html2image import Html2Image

app = FastAPI()

HACKATHON_NAME = "Intellithon"
HACKATHON_DATE = "October 10, 2025"
HACKATHON_TIME = "9:30 AM"
VENUE = "HITS, Chennai"

def create_ticket_html(team_name, members):
    # Create members HTML with names on left and colleges on right
    members_html = ""
    for i, member in enumerate(members, 1):
        members_html += f"""
            <div class="member-info">
                <span class="member-name">{member['name'].upper()}</span>
                <span class="member-college">{member['college']}</span>
            </div>
        """
    
    # Calculate dynamic height based on number of members
    # Base height of 500px + additional height for extra members beyond 3
    base_height = 500
    if len(members) > 3:
        additional_height = (len(members) - 3) * 30  # 30px per additional member
        ticket_height = base_height + additional_height
    else:
        ticket_height = base_height
    
    return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{ 
            font-family: 'Inter', sans-serif; 
            margin: 0;
            padding: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        .ticket {{
            width: 100vw; 
            height: {ticket_height}px; 
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 25%, #0f3460 75%, #533483 100%);
            border-radius: 0; 
            box-shadow: none;
            position: relative;
            overflow: hidden;
            padding: 35px 40px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        
        .ticket::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: 
                radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.2) 0%, transparent 50%);
            pointer-events: none;
        }}
        
        .top-section {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            position: relative;
            z-index: 2;
            margin-bottom: 20px;
        }}
        
        .event-info {{
            display: flex;
            flex-direction: column;
        }}
        
        .event-title {{
            color: white;
            font-size: 32px;
            font-weight: 800;
            line-height: 0.85;
            margin-bottom: 8px;
            background: linear-gradient(135deg, #64ffda, #ff6b9d);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        .event-year {{
            color: white;
            font-size: 28px;
            font-weight: 700;
            margin-top: -5px;
        }}
        
        .datetime-info {{
            color: white;
            text-align: right;
            font-size: 18px;
            font-weight: 600;
            line-height: 1.3;
        }}
        
        .middle-section {{
            position: relative;
            z-index: 2;
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            margin: 15px 0 25px 0;
            min-height: 200px;
        }}
        
        .team-name-section {{
            margin-bottom: 20px;
        }}
        
        .info-label {{
            font-size: 14px;
            color: #a0a9c0;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 1.2px;
            margin-bottom: 8px;
        }}
        
        .info-value {{
            font-size: 24px;
            font-weight: 600;
            color: white;
            line-height: 1.2;
        }}
        
        .members-section {{
            margin-bottom: 15px;
        }}
        
        .members-container {{
            display: flex;
            flex-direction: column;
            gap: 12px;
            /* Removed max-height constraint to show all members */
        }}
        
        .member-info {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 4px 0;
        }}
        
        .member-name {{
            font-size: 16px;
            font-weight: 600;
            color: white;
            flex: 1;
        }}
        
        .member-college {{
            font-size: 14px;
            color: #a0a9c0;
            font-weight: 400;
            text-align: right;
            flex: 1;
        }}
        
        .bottom-section {{
            position: relative;
            z-index: 2;
            display: flex;
            justify-content: center;
            align-items: flex-end;
            margin-top: auto;
            padding-bottom: 5px;
            min-height: 40px;
        }}
        
        .venue-info {{
            font-size: 18px;
            color: white;
            text-align: center;
            font-weight: 500;
        }}
        
        .venue-info strong {{
            color: #64ffda;
            font-weight: 700;
        }}
    </style>
</head>
<body>
    <div class="ticket">
        <div class="top-section">
            <div class="event-info">
                <div class="event-title">INTELL<br>ITHON</div>
                <div class="event-year">25</div>
            </div>
            <div class="datetime-info">
                {HACKATHON_DATE}<br>
                {HACKATHON_TIME}
            </div>
        </div>
        
        <div class="middle-section">
            <div class="team-name-section">
                <div class="info-label">TEAM NAME</div>
                <div class="info-value">{team_name.upper()}</div>
            </div>
            
            <div class="members-section">
                <div class="info-label">TEAM MEMBERS</div>
                <div class="members-container">
                    {members_html}
                </div>
            </div>
        </div>
        
        <div class="bottom-section">
            <div class="venue-info">
                Venue: <strong>{VENUE}</strong>
            </div>
        </div>
    </div>
</body>
</html>
""", ticket_height

@app.post("/generate-ticket")
async def generate_ticket(request: Request):
    data = await request.json()
    team_name = data.get("team_name")
    members = data.get("members")  # Expected format: [{"name": "John Doe", "college": "ABC College"}, ...]

    if not team_name or not members or len(members) == 0:
        return JSONResponse({"success": False, "message": "Missing required fields: team_name and members"}, status_code=400)

    # Validate members structure
    for member in members:
        if not isinstance(member, dict) or "name" not in member or "college" not in member:
            return JSONResponse({"success": False, "message": "Invalid member format. Each member should have 'name' and 'college' fields"}, status_code=400)

    # create HTML
    html, ticket_height = create_ticket_html(team_name, members)

    # save as PNG with dynamic dimensions based on content
    file_name = f"INTELLITHON_Ticket_{team_name.replace(' ', '_')}.png"
    # Full width dimensions to eliminate borders
    hti = Html2Image(size=(880, ticket_height + 70))  # Standard width, dynamic height
    hti.screenshot(html_str=html, save_as=file_name)

    return {
        "success": True, 
        "message": f"Ticket image generated for team {team_name}", 
        "file": file_name,
        "html": html
    }