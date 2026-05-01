import re

LEARN_DATA = """
const LearnData = [
  {
    id: 0,
    title: "📋 Voter Registration",
    steps: [
      {
        title: "🗳️ What is Voter Registration?",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🗳️ What is Voter Registration?</h2>
          <p>Voter registration is the process of adding your name to the Electoral Roll — the official list of citizens eligible to vote in a particular constituency. In India, you cannot vote in any election — Lok Sabha, Vidhan Sabha, or local body — unless your name appears on this list.</p>
          <p>The Electoral Roll is maintained and updated by the Election Commission of India (ECI) and is specific to your residential constituency. Every constituency has its own roll, and you can only be registered in one constituency at a time.</p>
          <p>The registration process is completely free of cost and can be done entirely online through the National Voters' Service Portal.</p>
          
          <div style="border-left: 4px solid var(--saffron); background: var(--navy-light); padding: 1.5rem; border-radius: 8px; margin: 2rem 0;">
            <h3 style="margin-top:0">📌 KEY FACTS ABOUT VOTER REGISTRATION</h3>
            <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
              <li>• <strong>Governed by:</strong> Representation of People Act, 1950</li>
              <li>• <strong>Maintained by:</strong> Election Commission of India (ECI)</li>
              <li>• <strong>Updated:</strong> Continuously + Special Summary Revision</li>
              <li>• <strong>Portal:</strong> <a href="https://voters.eci.gov.in" target="_blank" style="color:var(--saffron)">voters.eci.gov.in</a></li>
              <li>• <strong>Helpline:</strong> 1950</li>
              <li>• <strong>Cost:</strong> Completely FREE</li>
            </ul>
          </div>
          
          <h3>Why It Matters</h3>
          <p>Without registration, you cannot vote — even if you are an Indian citizen aged 18 or above. Registration also gives you your EPIC (Electors Photo Identity Card), India's official Voter ID card.</p>
        `
      },
      {
        title: "✅ Eligibility Checker",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">✅ Eligibility Checker</h2>
          <p>To register as a voter in India, you must meet all three conditions below. Use the interactive checker to find out if you qualify.</p>
          
          <div style="display:flex; flex-direction:column; gap:1rem; margin-top:2rem">
            <div class="vs-card" style="padding:1rem; display:flex; gap:1rem; align-items:center">
              <div style="font-size:2rem">🇮🇳</div>
              <div>
                <h3 style="margin:0">Indian Citizen</h3>
                <p style="margin:0; font-size:0.9rem; color:var(--muted)">You must be a citizen of India. Non-resident Indians (NRIs) with a valid Indian passport can register under a special NRI voter category using Form 6A.</p>
              </div>
            </div>
            
            <div class="vs-card" style="padding:1rem; display:flex; gap:1rem; align-items:center">
              <div style="font-size:2rem">🎂</div>
              <div style="flex:1">
                <h3 style="margin:0">18 Years or Older</h3>
                <p style="margin:0; font-size:0.9rem; color:var(--muted)">You must have completed 18 years of age on or before January 1 of the year the Electoral Roll is being revised. This date is called the 'qualifying date'.</p>
                <div style="margin-top:1rem; display:flex; gap:1rem; align-items:center">
                  <input type="date" id="age-check-input" class="vs-input" style="width:200px" onchange="LearnModule.checkAge()">
                  <div id="age-check-result" style="font-weight:bold"></div>
                </div>
              </div>
            </div>
            
            <div class="vs-card" style="padding:1rem; display:flex; gap:1rem; align-items:center">
              <div style="font-size:2rem">🏠</div>
              <div>
                <h3 style="margin:0">Ordinary Resident of the Constituency</h3>
                <p style="margin:0; font-size:0.9rem; color:var(--muted)">You must be an ordinary resident of the constituency where you want to register. This means the place where you normally live — your permanent or long-term address. You can only register in ONE constituency even if you own property in multiple places.</p>
              </div>
            </div>
          </div>
          
          <h3 style="margin-top:3rem">Special Categories</h3>
          <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:0.5rem; cursor:pointer">
            <summary style="font-weight:bold; color:var(--saffron)">▶ Can students living in hostels register?</summary>
            <p style="margin-top:1rem; margin-bottom:0">Yes. Students can register either at their home address or their current place of study. They must choose one and cannot register in both.</p>
          </details>
          <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:0.5rem; cursor:pointer">
            <summary style="font-weight:bold; color:var(--saffron)">▶ Can NRIs (Non-Resident Indians) register?</summary>
            <p style="margin-top:1rem; margin-bottom:0">Yes. NRIs holding a valid Indian passport who have not acquired citizenship of another country can register as overseas voters using Form 6A. They vote only in their home constituency.</p>
          </details>
          <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:0.5rem; cursor:pointer">
            <summary style="font-weight:bold; color:var(--saffron)">▶ Can homeless persons register?</summary>
            <p style="margin-top:1rem; margin-bottom:0">Yes. The ECI allows persons without a fixed address to register using the location where they ordinarily live as their address.</p>
          </details>
          <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:0.5rem; cursor:pointer">
            <summary style="font-weight:bold; color:var(--saffron)">▶ What disqualifies someone from registering?</summary>
            <p style="margin-top:1rem; margin-bottom:0">You cannot register if: you are not a citizen of India, you have been declared of unsound mind by a court, you have been disqualified under any law relating to corrupt practices or election offences.</p>
          </details>
        `
      },
      {
        title: "📋 Step-by-Step: Register Online",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📋 Step-by-Step: Register Online (Form 6)</h2>
          
          <div style="display:flex; flex-direction:column; gap:1.5rem; margin-top:2rem">
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">1</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">🌐 Visit voters.eci.gov.in</h3>
                <p style="margin:0; color:var(--muted)">Open the National Voters' Service Portal on any browser. The portal works on mobile, tablet, and desktop.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">2</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">👤 Click "New Registration"</h3>
                <p style="margin:0; color:var(--muted)">On the homepage, click the 'Register as New Voter' option. This will open Form 6 — the application for inclusion in the electoral roll.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">3</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">📍 Select Your State & District</h3>
                <p style="margin:0; color:var(--muted)">Choose your state from the dropdown, then your district, then your Assembly Constituency. Make sure this matches your current residential address.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">4</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">📝 Fill Your Personal Details</h3>
                <p style="margin:0; color:var(--muted)">Enter: Full name (as in Aadhaar/passport), date of birth, gender, father's/mother's/spouse's name, your complete residential address, and mobile number for OTP verification.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">5</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">📎 Upload Documents</h3>
                <p style="margin:0; color:var(--muted)">Upload scanned copies or clear photos of one age proof document, one address proof document, and one recent passport-size photograph.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">6</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">✍️ Submit & Get Reference Number</h3>
                <p style="margin:0; color:var(--muted)">Submit the form. You will receive a Reference ID via SMS and email. Save this — you will need it to track your application status.</p>
              </div>
            </div>
            
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="background:var(--saffron); color:var(--navy); width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; flex-shrink:0">7</div>
              <div>
                <h3 style="margin-top:0; margin-bottom:0.25rem">🔍 Track Your Application</h3>
                <p style="margin:0; color:var(--muted)">Visit voters.eci.gov.in → Track Application Status → Enter your Reference ID. Your application will be verified by the Booth Level Officer (BLO) who may visit your address.</p>
              </div>
            </div>
          </div>
          
          <div style="border: 1px solid var(--border); background: var(--navy-light); padding: 1.5rem; border-radius: 8px; margin-top: 2rem;">
            <h3 style="margin-top:0; color:var(--saffron)">📍 Prefer to register offline?</h3>
            <p style="margin-bottom:0">Visit your nearest Voter Registration Centre (usually at your local government office or school). Collect Form 6, fill it manually, attach self-attested copies of documents, and submit. You can also submit to your Booth Level Officer (BLO) directly.</p>
          </div>
        `
      },
      {
        title: "📎 Documents Required",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📎 Documents You Need</h2>
          <p>You need three types of documents to register: proof of age, proof of address, and a passport-size photograph. Below is the complete list of documents accepted by ECI for each category.</p>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">🎂 Proof of Age — Any ONE of these:</h3>
              <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
                <li>✅ Aadhaar Card (with DOB)</li>
                <li>✅ Birth Certificate</li>
                <li>✅ Class 10 Mark Sheet</li>
                <li>✅ Passport</li>
                <li>✅ PAN Card</li>
                <li>✅ Driving Licence</li>
              </ul>
            </div>
            
            <div class="vs-card">
              <h3 style="margin-top:0">🏠 Proof of Residence — Any ONE of these:</h3>
              <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
                <li>✅ Aadhaar Card (current address)</li>
                <li>✅ Bank/Post Office Passbook</li>
                <li>✅ Utility Bill (Electricity/Water/Gas)</li>
                <li>✅ Ration Card</li>
                <li>✅ Registered Rent Agreement</li>
                <li>✅ Passport / Driving Licence</li>
              </ul>
            </div>
          </div>
          
          <div style="background: rgba(255,153,51,0.1); border-left: 4px solid var(--saffron); padding: 1.5rem; border-radius: 4px; margin-top: 2rem;">
            <h3 style="margin-top:0; color:var(--saffron)">📸 Photograph Requirements:</h3>
            <ul style="margin-bottom:0; padding-left:1.5rem">
              <li>Recent (taken within 6 months)</li>
              <li>Passport-size (35mm x 45mm)</li>
              <li>Plain white or light background</li>
              <li>Clear face, no sunglasses, no cap</li>
              <li>Same photo will appear on your EPIC card</li>
            </ul>
          </div>
          
          <div style="border: 1px solid #E53E3E; background: rgba(229,62,62,0.1); border-left: 4px solid #E53E3E; padding: 1.5rem; border-radius: 4px; margin-top: 1rem;">
            <h3 style="margin-top:0; color:#E53E3E">⚠️ Important:</h3>
            <p style="margin-bottom:0">Documents must be self-attested (sign across your photo on each photocopy). Originals are not submitted — only copies.</p>
          </div>
        `
      },
      {
        title: "✏️ Update Details",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">✏️ Already Registered? Update Your Details</h2>
          <p>If your name is already on the electoral roll but you need to make changes — update your address, correct a spelling mistake, or update your photo — here are the forms you need.</p>
          
          <div style="overflow-x:auto; margin-top:2rem; margin-bottom:2rem">
            <table class="vs-table">
              <tr>
                <th>Situation</th>
                <th>Form</th>
                <th>Where to Submit</th>
              </tr>
              <tr>
                <td>New voter registration</td>
                <td><strong>Form 6</strong></td>
                <td>voters.eci.gov.in or BLO</td>
              </tr>
              <tr>
                <td>Register as overseas voter</td>
                <td><strong>Form 6A</strong></td>
                <td>voters.eci.gov.in</td>
              </tr>
              <tr>
                <td>Shift from another constituency</td>
                <td><strong>Form 6</strong></td>
                <td>voters.eci.gov.in</td>
              </tr>
              <tr>
                <td>Correct name / DOB / photo</td>
                <td><strong>Form 8</strong></td>
                <td>voters.eci.gov.in or BLO</td>
              </tr>
              <tr>
                <td>Change address within same constituency</td>
                <td><strong>Form 8A</strong></td>
                <td>voters.eci.gov.in or BLO</td>
              </tr>
              <tr>
                <td>Delete a duplicate entry</td>
                <td><strong>Form 7</strong></td>
                <td>voters.eci.gov.in</td>
              </tr>
            </table>
          </div>
          
          <div class="vs-card">
            <h3 style="margin-top:0; color:var(--saffron)">🔗 Link Aadhaar with Voter ID</h3>
            <p>The ECI encourages (not mandatory) linking your Aadhaar with your voter registration to eliminate duplicate entries.</p>
            <p style="margin-bottom:0"><strong>How to link:</strong> voters.eci.gov.in → Search Your Name → Link Aadhaar → Enter Aadhaar number → OTP verification</p>
          </div>
        `
      },
      {
        title: "🪪 Your EPIC Card",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🪪 Understanding Your EPIC Card</h2>
          
          <div style="max-width: 450px; margin: 2rem auto; background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.5); color: #333; font-family: sans-serif;">
            <div style="background: #111F38; color: white; padding: 10px; text-align: center; font-weight: bold; font-size: 14px; border-bottom: 4px solid var(--saffron);">
              ELECTION COMMISSION OF INDIA
            </div>
            <div style="padding: 15px; display: flex; gap: 15px;">
              <div style="width: 100px; height: 120px; background: #e0e0e0; border: 2px solid #ccc; display: flex; align-items: center; justify-content: center; color: #888; font-size: 12px; text-align: center;">
                Photo
              </div>
              <div style="flex: 1; font-size: 12px; line-height: 1.5;">
                <div style="margin-bottom: 5px;"><strong>Elector's Name:</strong> Bharat Kumar</div>
                <div style="margin-bottom: 5px;"><strong>Father's Name:</strong> Ram Kumar</div>
                <div style="margin-bottom: 5px;"><strong>DOB:</strong> 15-08-1995</div>
                <div style="margin-bottom: 5px;"><strong>Sex:</strong> Male</div>
              </div>
            </div>
            <div style="text-align: center; padding: 10px; border-top: 1px solid #eee;">
              <div style="font-weight: 900; font-size: 18px; letter-spacing: 2px;">VOTER ID CARD</div>
              <div style="font-family: monospace; font-size: 16px; margin-top: 5px;">ABC1234567</div>
            </div>
          </div>
          
          <h3>What is EPIC?</h3>
          <p>EPIC stands for Electors Photo Identity Card. It is India's official Voter ID card issued by the Election Commission of India. Your EPIC number is a unique 10-character identifier that links you to your entry in the Electoral Roll.</p>
          
          <h3>Do I need EPIC to vote?</h3>
          <p>EPIC is the primary ID for voting, but it is NOT the only one. The ECI accepts 12 alternative photo ID documents at polling booths. However, having an EPIC card is strongly recommended.</p>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">📥 How to get your EPIC:</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0">
                <li><strong>Physical card:</strong> Delivered by your BLO after registration is verified</li>
                <li><strong>e-EPIC (Digital):</strong> Download instantly from voters.eci.gov.in → Download e-EPIC</li>
              </ul>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">🔍 Lost your EPIC?</h3>
              <ol style="padding-left:1.5rem; margin-bottom:0">
                <li>Download e-EPIC online immediately</li>
                <li>For physical replacement, visit ERO office with FIR copy</li>
                <li>Fill Form 002 and pay nominal fee</li>
              </ol>
            </div>
          </div>
        `
      },
      {
        title: "🔍 Check Electoral Roll",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔍 How to Check If You're Registered</h2>
          
          <div class="grid-3" style="margin-top:2rem; margin-bottom:3rem">
            <div class="vs-card">
              <h3 style="margin-top:0">🌐 Online via ECI Portal</h3>
              <ol style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li style="margin-bottom:0.5rem">Go to electoralsearch.eci.gov.in</li>
                <li style="margin-bottom:0.5rem">Search by EPIC number OR by personal details</li>
                <li style="margin-bottom:0.5rem">View your entry</li>
                <li>Download your voter slip</li>
              </ol>
            </div>
            
            <div class="vs-card">
              <h3 style="margin-top:0">📱 Via Voter Helpline App</h3>
              <ol style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li style="margin-bottom:0.5rem">Download "Voter Helpline" app</li>
                <li style="margin-bottom:0.5rem">Enter name or EPIC</li>
                <li style="margin-bottom:0.5rem">View full entry</li>
                <li>Get booth & BLO contact</li>
              </ol>
            </div>
            
            <div class="vs-card">
              <h3 style="margin-top:0">📞 Via Helpline</h3>
              <p style="font-size:0.9rem; color:var(--muted)">Call <strong>1950</strong> (National Voter Helpline).</p>
              <p style="font-size:0.9rem; color:var(--muted); margin-bottom:0">Available in multiple Indian languages. Give your name and address — they will confirm your registration status.</p>
            </div>
          </div>
          
          <div style="background:var(--navy-light); padding:1.5rem; border-radius:8px; border:1px solid var(--border)">
            <h3 style="margin-top:0; color:var(--saffron)">What to check:</h3>
            <div class="grid-2">
              <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
                <li>☐ Full name spelled correctly</li>
                <li>☐ Father's/Mother's/Spouse's name correct</li>
                <li>☐ Date of birth correct</li>
              </ul>
              <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
                <li>☐ Address is your current address</li>
                <li>☐ Photo is recent and clear</li>
                <li>☐ Polling booth is near your address</li>
              </ul>
            </div>
            <p style="margin-top:1rem; margin-bottom:0; color:var(--muted)">If anything is wrong → Use Form 8 to correct it.</p>
          </div>
        `
      },
      {
        title: "📅 Registration Calendar",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📅 When Can You Register?</h2>
          <p>You can apply to register as a voter at any time of the year. However, there are specific periods called 'Special Summary Revision' when the ECI actively updates the electoral rolls.</p>
          
          <div class="timeline" style="margin-top:3rem; margin-bottom:3rem">
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">Throughout the Year</div>
                <h3 style="margin-top:0">Continuous Updating</h3>
                <p style="margin-bottom:0; color:var(--muted)">You can submit Form 6 at any time via voters.eci.gov.in. Applications are processed continuously by your ERO.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">October – November (Annual)</div>
                <h3 style="margin-top:0">Special Summary Revision</h3>
                <p style="margin-bottom:0; color:var(--muted)">The ECI announces the draft electoral roll. This is the best time to register, correct errors, or delete duplicate entries.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">January 1</div>
                <h3 style="margin-top:0">Qualifying Date</h3>
                <p style="margin-bottom:0; color:var(--muted)">The electoral roll is finalized using January 1 as the qualifying date. You must be 18 on or before this date to be included.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">Before Election Announcement</div>
                <h3 style="margin-top:0">Roll Freeze</h3>
                <p style="margin-bottom:0; color:var(--muted)">Once an election is announced and the Model Code of Conduct begins, the electoral roll for that election is frozen.</p>
              </div>
            </div>
          </div>
          
          <div style="border: 1px solid #E53E3E; background: rgba(229,62,62,0.1); border-left: 4px solid #E53E3E; padding: 1.5rem; border-radius: 4px; margin-bottom: 2rem;">
            <h3 style="margin-top:0; color:#E53E3E">⚠️ Do not wait!</h3>
            <p style="margin-bottom:0">Do not wait until elections are announced to register! Once the MCC kicks in, your registration will only be valid for the NEXT election.</p>
          </div>
          
          <a href="https://calendar.google.com/calendar/r/eventedit?text=Check+Voter+Registration+%E2%80%94+Special+Summary+Revision&recurrence=RRULE:FREQ=YEARLY&dates=20241015/20241016" target="_blank" class="vs-btn vs-btn--primary">📅 Add Annual Google Calendar Reminder →</a>
        `
      }
    ]
  },
  {
    id: 1,
    title: "🗳️ How to Vote on Polling Day",
    steps: [
      {
        title: "📋 Before Polling Day",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📋 Prepare Before Polling Day</h2>
          <p>Voting in India is straightforward once you know what to do. Preparation the day before makes the experience smooth and fast.</p>
          
          <div class="vs-card" style="margin-top:2rem; margin-bottom:2rem">
            <h3 style="margin-top:0; color:var(--saffron)">The Night Before:</h3>
            <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Confirm your name is on the electoral roll</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Note your Booth Number and Part Number</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Find your polling station address</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Check polling station on Google Maps</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Keep your valid photo ID ready (EPIC or alternate)</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Check polling hours (usually 7 AM to 6 PM)</li>
            </ul>
          </div>
          
          <div class="vs-card" style="margin-bottom:2rem">
            <h3 style="margin-top:0; color:var(--saffron)">On Polling Day Morning:</h3>
            <ul style="list-style-type:none; padding-left:0; margin-bottom:0; display:flex; flex-direction:column; gap:0.5rem">
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Carry your valid photo ID</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Wear comfortable clothing</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Carry water</li>
              <li><input type="checkbox" style="accent-color:var(--saffron)"> Do NOT wear any party symbols or colors</li>
            </ul>
          </div>
          
          <a href="https://maps.google.com?q=polling+booth+near+me" target="_blank" class="vs-btn vs-btn--primary" style="width:100%">📍 Find Polling Booth on Google Maps →</a>
        `
      },
      {
        title: "🪪 Valid ID to Vote",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🪪 Valid Identity Documents</h2>
          <p>You must carry at least one of the following photo ID documents to vote. The EPIC (Voter ID card) is the primary document, but the ECI accepts 11 additional alternatives.</p>
          
          <div style="border: 2px solid var(--saffron); background: rgba(255,153,51,0.1); padding: 1.5rem; border-radius: 8px; margin-top: 2rem; margin-bottom: 2rem; text-align:center">
            <h3 style="margin-top:0; color:var(--saffron)">🥇 PRIMARY: EPIC Card (Voter ID)</h3>
            <p style="margin-bottom:0">Your Electors Photo Identity Card is the easiest and most recognized document. Digital e-EPIC on your phone is also accepted.</p>
          </div>
          
          <h3>Other Accepted Documents:</h3>
          <div class="grid-3" style="margin-bottom:2rem">
            <div class="vs-card" style="padding:1rem; text-align:center">🆔 Aadhaar Card</div>
            <div class="vs-card" style="padding:1rem; text-align:center">🚗 Driving Licence</div>
            <div class="vs-card" style="padding:1rem; text-align:center">✈️ Passport</div>
            <div class="vs-card" style="padding:1rem; text-align:center">📋 PAN Card</div>
            <div class="vs-card" style="padding:1rem; text-align:center">🏦 Passbook with photo</div>
            <div class="vs-card" style="padding:1rem; text-align:center">💼 MNREGA Job Card</div>
            <div class="vs-card" style="padding:1rem; text-align:center">🏥 Health Smart Card</div>
            <div class="vs-card" style="padding:1rem; text-align:center">👴 Pension Document</div>
            <div class="vs-card" style="padding:1rem; text-align:center">🏛️ Govt Official ID</div>
          </div>
          
          <div style="border: 1px solid #E53E3E; background: rgba(229,62,62,0.1); border-left: 4px solid #E53E3E; padding: 1.5rem; border-radius: 4px;">
            <h3 style="margin-top:0; color:#E53E3E">⚠️ Important Rule:</h3>
            <p style="margin-bottom:0">The document you carry must have your photograph. Documents without a photo are NOT accepted.</p>
          </div>
        `
      },
      {
        title: "🏫 At the Polling Station",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🏫 What Happens Inside</h2>
          <p>A polling station is usually set up in a school, community hall, or government building. Here is exactly what happens from the moment you arrive.</p>
          
          <div style="display:flex; flex-direction:column; gap:1.5rem; margin-top:2rem; margin-bottom:3rem">
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">🚶</div>
              <div><h3 style="margin:0">1. Join the Queue</h3><p style="margin:0; color:var(--muted)">Separate queues for men and women. Senior citizens (80+) and PwD voters get priority access.</p></div>
            </div>
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">🔍</div>
              <div><h3 style="margin:0">2. First Polling Officer</h3><p style="margin:0; color:var(--muted)">Checks your name on the Electoral Roll. Show your ID document here.</p></div>
            </div>
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">✍️</div>
              <div><h3 style="margin:0">3. Second Polling Officer</h3><p style="margin:0; color:var(--muted)">Sign or put your thumb impression in the Voter Register. This is the official record.</p></div>
            </div>
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">🖊️</div>
              <div><h3 style="margin:0">4. Third Polling Officer</h3><p style="margin:0; color:var(--muted)">Applies indelible ink (Lal Batti) on your LEFT INDEX FINGER.</p></div>
            </div>
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">🗳️</div>
              <div><h3 style="margin:0">5. Vote on the EVM</h3><p style="margin:0; color:var(--muted)">Enter voting compartment. Press blue button next to candidate. Listen for beep.</p></div>
            </div>
            <div style="display:flex; gap:1rem; align-items:flex-start">
              <div style="font-size:1.5rem; flex-shrink:0">👁️</div>
              <div><h3 style="margin:0">6. VVPAT Verification</h3><p style="margin:0; color:var(--muted)">Check the printed slip through the glass window for 7 seconds.</p></div>
            </div>
          </div>
          
          <div class="vs-card">
            <h3 style="margin-top:0; color:var(--saffron)">📜 Know Your Rights:</h3>
            <ul style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
              <li>You have the right to vote in secret</li>
              <li>If an EVM malfunctions, request the Presiding Officer to fix it</li>
              <li>If you make a mistake before pressing the button, tell the officer for a Tender Ballot</li>
              <li>Photography is strictly prohibited</li>
            </ul>
          </div>
        `
      },
      {
        title: "⚡ EVM Simulator",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">⚡ How to Use the EVM</h2>
          <p>The Electronic Voting Machine consists of two units: the Control Unit (operated by the officer) and the Ballot Unit (used by you in the compartment).</p>
          
          <div class="evm-sim" style="margin-top:2rem">
            <div class="evm-bu">
              <div class="evm-row">
                <span>01 | Candidate A | 🌸</span>
                <div style="display:flex; align-items:center">
                  <button class="evm-btn" onclick="LearnModule.castVote('Candidate A')"></button>
                  <div class="evm-lamp"></div>
                </div>
              </div>
              <div class="evm-row">
                <span>02 | Candidate B | ⭐</span>
                <div style="display:flex; align-items:center">
                  <button class="evm-btn" onclick="LearnModule.castVote('Candidate B')"></button>
                  <div class="evm-lamp"></div>
                </div>
              </div>
              <div class="evm-row">
                <span>03 | Candidate C | 🌿</span>
                <div style="display:flex; align-items:center">
                  <button class="evm-btn" onclick="LearnModule.castVote('Candidate C')"></button>
                  <div class="evm-lamp"></div>
                </div>
              </div>
              <div class="evm-row" style="margin-top:20px; border-top:2px solid #A0AEC0">
                <span>NOTA | None of the Above | ❌</span>
                <div style="display:flex; align-items:center">
                  <button class="evm-btn" onclick="LearnModule.castVote('NOTA')"></button>
                  <div class="evm-lamp"></div>
                </div>
              </div>
            </div>
            
            <div class="evm-cu">
              <div class="evm-display" id="evm-lcd">READY</div>
              <button class="vs-btn vs-btn--secondary" style="width:100%; font-size:0.8rem; padding:5px" onclick="document.getElementById('evm-lcd').textContent='READY'; document.querySelectorAll('.evm-lamp').forEach(l=>l.classList.remove('on')); document.getElementById('vvpat-slip').classList.remove('show'); document.getElementById('vvpat-container').style.display='none';">Reset Demo</button>
              
              <div id="vvpat-container" class="vvpat-box" style="margin-top:20px; width:150px; height:120px; background:#333; border:3px solid #111; overflow:hidden; position:relative; display:none">
                <div id="vvpat-slip" class="vvpat-slip" style="width:130px; left:10px; padding:5px; background:white; font-size:10px; font-family:monospace; font-weight:bold; color:black; text-align:center;">
                  ECI<br><span id="vvpat-name">NAME</span><br>VOTED
                </div>
              </div>
            </div>
          </div>
          
          <div style="margin-top:2rem">
            <h3>Instructions:</h3>
            <ol style="padding-left:1.5rem; color:var(--muted)">
              <li>Press the blue button next to your chosen candidate above.</li>
              <li>Notice the red lamp light up confirming your selection.</li>
              <li>Watch the Control Unit display switch to "VOTED".</li>
              <li>Observe the VVPAT slip appear for 7 seconds.</li>
            </ol>
          </div>
        `
      },
      {
        title: "🧾 Understanding VVPAT",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🧾 What is VVPAT?</h2>
          <p>VVPAT stands for Voter Verifiable Paper Audit Trail. It is a transparent box attached to the EVM that prints a paper slip showing which candidate you just voted for. This slip is visible through a glass window for exactly 7 seconds before it automatically falls into a sealed compartment below.</p>
          
          <div class="grid-2" style="margin-top:2rem; margin-bottom:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">📌 Key Facts:</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li><strong>7 seconds:</strong> Duration the slip is visible</li>
                <li><strong>Sealed:</strong> Slip falls into a sealed box</li>
                <li><strong>Audit:</strong> 5 random booths' slips are manually counted per constituency</li>
                <li><strong>No Photos:</strong> Taking a photo of the slip is illegal</li>
              </ul>
            </div>
            
            <div class="vs-card">
              <h3 style="margin-top:0">⚖️ EVM vs Paper Ballot</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li>EVM provides instant results, paper takes days.</li>
                <li>EVM eliminates invalid/rejected votes.</li>
                <li>VVPAT adds the verifiability of paper back to the electronic system.</li>
              </ul>
            </div>
          </div>
        `
      },
      {
        title: "🚫 What is NOTA?",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🚫 Understanding NOTA</h2>
          <p>NOTA — None of the Above — is an option on the EVM that allows you to formally register your dissatisfaction with ALL candidates in your constituency without abstaining from voting.</p>
          
          <div style="border: 1px solid var(--saffron); background: var(--navy-light); padding: 1.5rem; border-radius: 8px; margin-top: 2rem; margin-bottom: 2rem">
            <h3 style="margin-top:0; color:var(--saffron)">⚠️ The Legal Effect of NOTA:</h3>
            <p>Your NOTA vote IS counted and appears in official results. However, under current Indian law:</p>
            <ul style="padding-left:1.5rem; margin-bottom:0">
              <li>Even if NOTA gets the most votes, the candidate with the highest votes among actual candidates wins.</li>
              <li>NOTA does NOT trigger a re-election.</li>
              <li>NOTA does NOT disqualify any candidate.</li>
            </ul>
          </div>
          
          <p>NOTA's power is symbolic — it sends a message to political parties that voters are unhappy with their candidate choices, but it does not change the election outcome mathematically.</p>
        `
      },
      {
        title: "♿ Special Provisions",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">♿ Voting for Everyone</h2>
          <p>The Election Commission of India has made special provisions to ensure that every eligible voter can exercise their vote.</p>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">🧓 Senior Citizens (80+)</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li><strong>Postal Ballot:</strong> Vote from home by mail</li>
                <li><strong>Home Voting:</strong> ECI team visits home with EVM (pilot areas)</li>
                <li><strong>Priority Queue:</strong> Direct entry at polling station</li>
              </ul>
            </div>
            
            <div class="vs-card">
              <h3 style="margin-top:0">♿ Persons with Disabilities</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; font-size:0.9rem; color:var(--muted)">
                <li><strong>Braille EVMs:</strong> Available in select constituencies</li>
                <li><strong>Companion:</strong> May bring an assistant (18+) into compartment</li>
                <li><strong>Wheelchair Access:</strong> Ramps at all stations</li>
              </ul>
            </div>
            
            <div class="vs-card" style="grid-column: 1 / -1">
              <h3 style="margin-top:0">📮 Postal Ballots</h3>
              <p style="font-size:0.9rem; color:var(--muted)">Available for 80+, PwD, essential service workers, and election staff. Apply to your ERO in advance using Form 12D. You will receive a physical ballot paper to mark and mail back before counting day.</p>
            </div>
          </div>
        `
      }
    ]
  },
  {
    id: 2,
    title: "🏛️ Types of Elections in India",
    steps: [
      {
        title: "🏛️ India's Three-Tier Structure",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🏛️ Three-Tier Democratic Structure</h2>
          <p>India holds elections at three distinct levels of government. Together, they form the world's largest democratic exercise.</p>
          
          <div style="display:flex; flex-direction:column; align-items:center; gap:10px; margin: 3rem 0;">
            <div style="background:var(--saffron); color:var(--navy); padding:1rem 2rem; border-radius:4px; font-weight:bold; width:200px; text-align:center">
              UNION GOVT<br><span style="font-size:0.8rem; font-weight:normal">Lok Sabha (All India)</span>
            </div>
            <div style="background:#cc7a28; color:var(--white); padding:1rem 2rem; border-radius:4px; font-weight:bold; width:300px; text-align:center">
              STATE GOVT<br><span style="font-size:0.8rem; font-weight:normal">Vidhan Sabha (States)</span>
            </div>
            <div style="background:#995c1e; color:var(--white); padding:1rem 2rem; border-radius:4px; font-weight:bold; width:400px; text-align:center">
              LOCAL GOVT<br><span style="font-size:0.8rem; font-weight:normal">Panchayats & Municipalities</span>
            </div>
          </div>
          
          <div class="vs-card">
            <h3 style="margin-top:0">🌍 Scale of India's Elections:</h3>
            <p style="color:var(--muted); margin-bottom:0">96.8 crore registered voters • 10.5 lakh polling stations • 543 Lok Sabha constituencies • 4,033 Vidhan Sabha constituencies • ~30 lakh elected local representatives.</p>
          </div>
        `
      },
      {
        title: "🏛️ Lok Sabha",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🏛️ Lok Sabha (House of the People)</h2>
          <p>In each of the 543 Lok Sabha constituencies, voters directly elect one Member of Parliament (MP). The political party or coalition that wins 272+ seats forms the National Government, and their leader becomes Prime Minister.</p>
          
          <table class="vs-table" style="margin-top:2rem">
            <tr><td><strong>System:</strong></td><td>First Past The Post (FPTP)</td></tr>
            <tr><td><strong>Seats:</strong></td><td>543 elected</td></tr>
            <tr><td><strong>Term:</strong></td><td>5 years</td></tr>
            <tr><td><strong>Who Votes:</strong></td><td>All registered citizens 18+</td></tr>
            <tr><td><strong>Who Contests:</strong></td><td>Citizens 25+ years old</td></tr>
          </table>
          
          <div class="vs-card" style="margin-top:2rem">
            <h3 style="margin-top:0">Reserved Seats:</h3>
            <p style="margin-bottom:0; color:var(--muted)">84 seats reserved for Scheduled Castes (SC). 47 seats reserved for Scheduled Tribes (ST). Reservation extended until 2030.</p>
          </div>
        `
      },
      {
        title: "🏛️ Rajya Sabha",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🏛️ Rajya Sabha (Council of States)</h2>
          <p>Unlike the Lok Sabha, Rajya Sabha members are NOT directly elected by ordinary citizens. They are elected by the MLAs of State Assemblies.</p>
          
          <table class="vs-table" style="margin-top:2rem; margin-bottom:2rem">
            <tr><td><strong>System:</strong></td><td>Proportional Representation (Single Transferable Vote)</td></tr>
            <tr><td><strong>Seats:</strong></td><td>245 (233 elected + 12 nominated)</td></tr>
            <tr><td><strong>Term:</strong></td><td>6 years (1/3rd retire every 2 years)</td></tr>
            <tr><td><strong>Who Votes:</strong></td><td>Elected MLAs of States</td></tr>
          </table>
          
          <div style="background:var(--navy-light); border:1px solid var(--border); padding:1.5rem; border-radius:8px">
            <h3 style="margin-top:0; color:var(--saffron)">Permanent House</h3>
            <p style="margin-bottom:0">The Rajya Sabha is never fully dissolved. Elections happen continuously as members complete their 6-year terms.</p>
          </div>
        `
      },
      {
        title: "🗺️ State & Local Elections",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🗺️ State & Local Body Elections</h2>
          
          <div style="margin-bottom:2rem">
            <h3 style="color:var(--saffron)">Vidhan Sabha (State Assembly)</h3>
            <p style="color:var(--muted)">Directly elected by voters using FPTP. Members are MLAs. The majority party forms the State Government and appoints the Chief Minister. Terms are 5 years.</p>
          </div>
          
          <div style="margin-bottom:2rem">
            <h3 style="color:var(--saffron)">Panchayati Raj (Village)</h3>
            <p style="color:var(--muted)">Three tiers: Gram Panchayat, Block Panchayat, Zila Parishad. Conducted by State Election Commissions. 33-50% seats reserved for women.</p>
          </div>
          
          <div>
            <h3 style="color:var(--saffron)">Municipalities (Urban)</h3>
            <p style="color:var(--muted)">Municipal Corporations for large cities (Mayor, Corporators), Municipal Councils for towns. Responsible for local infrastructure and services.</p>
          </div>
        `
      },
      {
        title: "🔄 Other Elections",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔄 By-Elections & Presidential</h2>
          
          <div class="vs-card" style="margin-bottom:2rem">
            <h3 style="margin-top:0">By-Elections (उपचुनाव)</h3>
            <p style="color:var(--muted); margin-bottom:0">Held to fill a single vacancy caused by death, resignation, or disqualification of an MP/MLA. Must be held within 6 months. The winner serves only the remainder of the original 5-year term.</p>
          </div>
          
          <div class="vs-card">
            <h3 style="margin-top:0">Presidential Election</h3>
            <p style="color:var(--muted)">Indirectly elected by an Electoral College consisting of all elected MPs (Lok Sabha + Rajya Sabha) and all elected MLAs. Uses Proportional Representation. The value of an MLA's vote varies based on their state's population.</p>
          </div>
        `
      },
      {
        title: "🌍 Global Comparison",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🌍 How India Compares</h2>
          
          <div style="overflow-x:auto; margin-top:2rem">
            <table class="vs-table">
              <tr><th>Country</th><th>System</th><th>Voting Age</th><th>Compulsory?</th></tr>
              <tr><td><strong>India</strong></td><td>FPTP</td><td>18</td><td>No</td></tr>
              <tr><td><strong>UK</strong></td><td>FPTP</td><td>18</td><td>No</td></tr>
              <tr><td><strong>USA</strong></td><td>Electoral College</td><td>18</td><td>No</td></tr>
              <tr><td><strong>Germany</strong></td><td>Mixed (PR)</td><td>18</td><td>No</td></tr>
              <tr><td><strong>Australia</strong></td><td>Preferential</td><td>18</td><td>Yes</td></tr>
              <tr><td><strong>Brazil</strong></td><td>Two-Round</td><td>16 (opt), 18</td><td>Yes</td></tr>
            </table>
          </div>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">First Past The Post (FPTP)</h3>
              <p style="font-size:0.9rem; color:var(--muted); margin-bottom:0">Simple, fast, clear majorities. But a candidate can win with less than 50% of the vote (e.g. 30% wins if others get 25%, 25%, 20%). Used in India & UK.</p>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">Proportional Rep. (PR)</h3>
              <p style="font-size:0.9rem; color:var(--muted); margin-bottom:0">Every vote counts proportionally (30% vote = 30% seats). Often leads to coalition governments. Used in Israel & Germany.</p>
            </div>
          </div>
        `
      }
    ]
  },
  {
    id: 3,
    title: "⚡ EVM & VVPAT Deep Dive",
    steps: [
      {
        title: "📜 History of EVMs",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📜 EVM Journey in India</h2>
          
          <div class="timeline" style="margin-top:2rem">
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">1952</div>
                <h3>First General Election</h3>
                <p style="margin-bottom:0; color:var(--muted)">Used paper ballots. Voters placed ballot papers in separate boxes for each candidate.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">1982</div>
                <h3>First EVM Trial</h3>
                <p style="margin-bottom:0; color:var(--muted)">First used experimentally in Paravur Assembly constituency, Kerala.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">2004</div>
                <h3>Nationwide Deployment</h3>
                <p style="margin-bottom:0; color:var(--muted)">First Lok Sabha election where EVMs were used in ALL 543 constituencies.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">2013</div>
                <h3>VVPAT Introduced</h3>
                <p style="margin-bottom:0; color:var(--muted)">Supreme Court ordered VVPAT to provide a paper trail for electronic voting.</p>
              </div>
            </div>
          </div>
        `
      },
      {
        title: "🔧 EVM Specs",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔧 EVM Architecture</h2>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">🖥️ Control Unit</h3>
              <ul style="padding-left:1.5rem; color:var(--muted); font-size:0.9rem">
                <li>Operated by Polling Officer</li>
                <li>Manufactured ONLY by BEL and ECIL (Govt)</li>
                <li>Battery operated (no electricity needed)</li>
                <li>Stores total votes in single-write memory</li>
              </ul>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">⌨️ Ballot Unit</h3>
              <ul style="padding-left:1.5rem; color:var(--muted); font-size:0.9rem">
                <li>Used by voter in compartment</li>
                <li>Up to 16 candidates per unit</li>
                <li>Max 4 units can be linked (64 candidates)</li>
                <li>Candidate labels printed locally</li>
              </ul>
            </div>
          </div>
        `
      },
      {
        title: "🔒 Security Features",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔒 EVM Security Layers</h2>
          
          <div style="display:flex; flex-direction:column; gap:1rem; margin-top:2rem">
            <div class="vs-card" style="padding:1rem">
              <h3 style="margin:0; color:var(--saffron)">1. Physical Isolation</h3>
              <p style="margin:0; font-size:0.9rem; color:var(--muted)">No WiFi, no Bluetooth, no internet, no USB port. Physically standalone machines.</p>
            </div>
            <div class="vs-card" style="padding:1rem">
              <h3 style="margin:0; color:var(--saffron)">2. One-Time Programmable Chip</h3>
              <p style="margin:0; font-size:0.9rem; color:var(--muted)">Software is burned into the chip at the factory and cannot be reprogrammed or altered.</p>
            </div>
            <div class="vs-card" style="padding:1rem">
              <h3 style="margin:0; color:var(--saffron)">3. Double Randomization</h3>
              <p style="margin:0; font-size:0.9rem; color:var(--muted)">Machines are randomized via software lottery before allocation to constituency, and again before allocation to booth.</p>
            </div>
            <div class="vs-card" style="padding:1rem">
              <h3 style="margin:0; color:var(--saffron)">4. Mock Poll</h3>
              <p style="margin:0; font-size:0.9rem; color:var(--muted)">1000+ votes cast before actual polling in presence of political agents to verify accuracy.</p>
            </div>
            <div class="vs-card" style="padding:1rem">
              <h3 style="margin:0; color:var(--saffron)">5. Tamper-Evident Seals</h3>
              <p style="margin:0; font-size:0.9rem; color:var(--muted)">Multiple physical numbered seals applied at every stage, signed by agents.</p>
            </div>
          </div>
        `
      },
      {
        title: "❓ Controversies & Answers",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">❓ EVM Questions Answered</h2>
          
          <div style="margin-top:2rem">
            <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:1rem; cursor:pointer">
              <summary style="font-weight:bold; color:var(--saffron)">Q: Can EVMs be hacked via mobile signals?</summary>
              <p style="margin-top:1rem; margin-bottom:0; color:var(--muted)">No. EVMs have no wireless capability — no SIM card, no WiFi. This has been verified by technical experts.</p>
            </details>
            
            <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:1rem; cursor:pointer">
              <summary style="font-weight:bold; color:var(--saffron)">Q: Can EVMs be tampered physically?</summary>
              <p style="margin-top:1rem; margin-bottom:0; color:var(--muted)">Physical tampering breaks numbered seals. EVMs are guarded 24/7 in strong rooms by Central Armed Police Forces.</p>
            </details>
            
            <details style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-bottom:1rem; cursor:pointer">
              <summary style="font-weight:bold; color:var(--saffron)">Q: Why don't Western democracies use EVMs?</summary>
              <p style="margin-top:1rem; margin-bottom:0; color:var(--muted)">Some tried and reverted to paper due to lack of a paper trail. India introduced VVPAT specifically to solve this verifiability issue.</p>
            </details>
          </div>
        `
      },
      {
        title: "🗺️ Lifecycle of an EVM",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🗺️ Factory to Results</h2>
          
          <ol style="padding-left:1.5rem; line-height:2; margin-top:2rem; color:var(--muted)">
            <li><strong style="color:var(--white)">Manufacturing:</strong> Built by BEL/ECIL.</li>
            <li><strong style="color:var(--white)">First Level Checking:</strong> Tested in front of parties.</li>
            <li><strong style="color:var(--white)">Ballot Input:</strong> Printed candidate lists inserted.</li>
            <li><strong style="color:var(--white)">Randomization:</strong> Assigned to random booths.</li>
            <li><strong style="color:var(--white)">Mock Poll:</strong> Tested on polling morning.</li>
            <li><strong style="color:var(--white)">Polling Day:</strong> Sealed and used for voting.</li>
            <li><strong style="color:var(--white)">Strong Room:</strong> Stored under 24/7 guard.</li>
            <li><strong style="color:var(--white)">Counting Day:</strong> Result button pressed for tally.</li>
            <li><strong style="color:var(--white)">Storage:</strong> Kept for 45 days in case of court disputes.</li>
          </ol>
        `
      },
      {
        title: "⚖️ EVM vs Paper Ballot",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">⚖️ Honest Comparison</h2>
          
          <table class="vs-table" style="margin-top:2rem">
            <tr>
              <th>Feature</th>
              <th>Paper Ballot</th>
              <th>EVM + VVPAT</th>
            </tr>
            <tr>
              <td><strong>Speed</strong></td>
              <td>Slow (days to count)</td>
              <td>Fast (hours to count)</td>
            </tr>
            <tr>
              <td><strong>Accuracy</strong></td>
              <td>Human error possible</td>
              <td>Machine precision</td>
            </tr>
            <tr>
              <td><strong>Invalid Votes</strong></td>
              <td>High (bad ink marks)</td>
              <td>Zero</td>
            </tr>
            <tr>
              <td><strong>Booth Capturing</strong></td>
              <td>Easy ballot stuffing</td>
              <td>Slow (5 votes/min limit)</td>
            </tr>
            <tr>
              <td><strong>Verifiability</strong></td>
              <td>Physical paper count</td>
              <td>Electronic + Sample Paper Audit</td>
            </tr>
          </table>
        `
      }
    ]
  },
  {
    id: 4,
    title: "📊 How Votes are Counted",
    steps: [
      {
        title: "🔒 The Strong Room",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔒 The Strong Room</h2>
          <p>After polling ends, EVMs are transported under heavy security to a centralized location called the Strong Room until counting day.</p>
          
          <div class="vs-card" style="margin-top:2rem">
            <h3 style="margin-top:0">Security Measures:</h3>
            <ul style="padding-left:1.5rem; margin-bottom:0; color:var(--muted)">
              <li><strong>Locks:</strong> Multiple padlocks by RO and candidates.</li>
              <li><strong>CCTV:</strong> 24/7 video surveillance.</li>
              <li><strong>Guards:</strong> Central Armed Police Forces (CAPF) outside.</li>
              <li><strong>Agents:</strong> Candidate agents can camp outside 24/7 to watch.</li>
            </ul>
          </div>
          
          <div style="background:var(--navy-light); padding:1rem; border-radius:8px; margin-top:1.5rem">
            <h3 style="margin-top:0; color:var(--saffron)">Form 17C</h3>
            <p style="margin-bottom:0; font-size:0.9rem">Prepared at the polling booth, it records the exact number of votes cast. Candidates use it on counting day to ensure the EVM count matches the booth record.</p>
          </div>
        `
      },
      {
        title: "📊 Counting Setup",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📊 Counting Day Setup</h2>
          
          <p>Counting takes place in large halls with typically 14 counting tables. A constituency with 200 polling stations will require about 14-15 rounds of counting.</p>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">Who is Present?</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; color:var(--muted); font-size:0.9rem">
                <li>Returning Officer (RO)</li>
                <li>ECI Counting Observers</li>
                <li>Candidate Counting Agents (1 per table)</li>
                <li>Counting Staff</li>
              </ul>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">Pre-Checks</h3>
              <ul style="padding-left:1.5rem; margin-bottom:0; color:var(--muted); font-size:0.9rem">
                <li>EVM seals checked</li>
                <li>Seals verified against Form 17C</li>
                <li>Lots drawn for the 5 VVPAT booths</li>
              </ul>
            </div>
          </div>
        `
      },
      {
        title: "🔄 The Counting Process",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🔄 Round by Round</h2>
          
          <div style="border-left: 4px solid var(--saffron); padding-left: 1rem; margin-bottom: 2rem">
            <strong>8:00 AM:</strong> Counting always begins with Postal Ballots (manual count). EVM counting starts 30 minutes later.
          </div>
          
          <div style="background:var(--navy-light); padding:1.5rem; border-radius:8px; margin-bottom:2rem">
            <h3 style="margin-top:0">Interactive Tally Simulator</h3>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem">
              <span id="tally-round-txt">Round 0 / 5</span>
              <button class="vs-btn vs-btn--primary" id="btn-start-count" onclick="LearnModule.startTally()">Start Count</button>
            </div>
            <table class="vs-table" style="font-family:monospace; text-align:right">
              <tr><th style="text-align:left">Candidate</th><th>R1</th><th>R2</th><th>R3</th><th>R4</th><th>R5</th><th>Total</th></tr>
              <tr><td style="text-align:left">Candidate A</td><td id="r1-a">-</td><td id="r2-a">-</td><td id="r3-a">-</td><td id="r4-a">-</td><td id="r5-a">-</td><td id="tot-a" style="font-weight:bold; color:var(--saffron)">0</td></tr>
              <tr><td style="text-align:left">Candidate B</td><td id="r1-b">-</td><td id="r2-b">-</td><td id="r3-b">-</td><td id="r4-b">-</td><td id="r5-b">-</td><td id="tot-b" style="font-weight:bold; color:var(--saffron)">0</td></tr>
            </table>
          </div>
          
          <p style="font-size:0.9rem; color:var(--muted)"><em>Note: Early TV "trends" show incomplete counts. A candidate leading in Round 2 might lose by Round 15.</em></p>
        `
      },
      {
        title: "🧾 VVPAT Verification",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">🧾 The VVPAT Paper Count</h2>
          <p>In each constituency, 5 polling stations are randomly selected by draw of lots for VVPAT verification.</p>
          
          <ol style="padding-left:1.5rem; line-height:2; margin-top:2rem; color:var(--muted)">
            <li>RO draws 5 polling stations by lot.</li>
            <li>VVPAT boxes opened and slips sorted by candidate.</li>
            <li>Slips manually counted.</li>
            <li>Count compared against the electronic EVM total.</li>
            <li>If there is a mismatch, the VVPAT paper count overrides the EVM.</li>
          </ol>
          
          <div class="vs-card" style="margin-top:2rem">
            <h3 style="margin-top:0; color:var(--saffron)">Supreme Court Ruling</h3>
            <p style="margin-bottom:0; font-size:0.9rem">In April 2024, the Supreme Court upheld the 5-booth system, noting there was no evidence of systematic EVM-VVPAT mismatches in past elections.</p>
          </div>
        `
      },
      {
        title: "📋 Declaration of Results",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📋 From Count to Official Result</h2>
          
          <div class="grid-2" style="margin-top:2rem">
            <div class="vs-card">
              <h3 style="margin-top:0">1. Form 20</h3>
              <p style="font-size:0.9rem; color:var(--muted)">The RO prepares Form 20 — the Final Result Sheet listing all candidates and votes. Signed by RO and agents.</p>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">2. Declaration</h3>
              <p style="font-size:0.9rem; color:var(--muted)">RO formally announces the winner and margin of victory over a public address system.</p>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">3. Certificate</h3>
              <p style="font-size:0.9rem; color:var(--muted)">The winner receives the Certificate of Election as proof they are now an MP/MLA.</p>
            </div>
            <div class="vs-card">
              <h3 style="margin-top:0">4. Notification</h3>
              <p style="font-size:0.9rem; color:var(--muted)">ECI officially notifies the Parliament/Assembly of the results so members can take oath.</p>
            </div>
          </div>
        `
      },
      {
        title: "⚖️ Disputes & Recounts",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">⚖️ Disputes & Recounts</h2>
          
          <div style="background:var(--navy-light); padding:1.5rem; border-radius:8px; margin-bottom:2rem">
            <h3 style="margin-top:0">Election Petition</h3>
            <p style="color:var(--muted); margin-bottom:0">Any candidate/voter can challenge a result in the High Court within 45 days. Grounds include corrupt practices, bribery, or improper nomination. The court can void the election or disqualify the winner.</p>
          </div>
          
          <div class="vs-card">
            <h3 style="margin-top:0">Recounts</h3>
            <p style="color:var(--muted); margin-bottom:0">Candidates can request a recount before the result is declared. In EVM elections, a recount simply means pressing the Result button again to re-verify the electronic memory.</p>
          </div>
        `
      }
    ]
  },
  {
    id: 5,
    title: "🚨 Model Code of Conduct (MCC)",
    steps: [
      {
        title: "📋 What is the MCC?",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📋 Understanding the MCC</h2>
          <p>The Model Code of Conduct is a set of guidelines issued by the ECI that political parties, candidates, and governments must follow from the date elections are announced until results are declared.</p>
          
          <div style="border-left: 4px solid var(--saffron); padding-left: 1rem; margin: 2rem 0">
            <strong>Important:</strong> The MCC is NOT a law enacted by Parliament. However, it is strictly enforced by the ECI under Article 324 of the Constitution.
          </div>
          
          <h3>Four Main Purposes:</h3>
          <ul style="padding-left:1.5rem; color:var(--muted); line-height:1.8">
            <li><strong>Level Playing Field:</strong> Prevent ruling party from misusing govt machinery.</li>
            <li><strong>Clean Campaign:</strong> Prevent hate speech and divisive appeals.</li>
            <li><strong>Voter Freedom:</strong> Prevent bribery and intimidation.</li>
            <li><strong>Govt Neutrality:</strong> Prevent announcement of new schemes to woo voters.</li>
          </ul>
        `
      },
      {
        title: "✅ Do's and ❌ Don'ts",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">✅ Do's and ❌ Don'ts</h2>
          
          <div class="grid-2" style="margin-top:2rem">
            <div style="background:rgba(19,136,8,0.1); border:1px solid var(--green); padding:1rem; border-radius:8px">
              <h3 style="color:var(--green); margin-top:0">✅ Allowed</h3>
              <ul style="padding-left:1rem; color:var(--white); font-size:0.9rem; margin-bottom:0; line-height:1.8">
                <li>Hold public rallies (with permission)</li>
                <li>Distribute manifestos</li>
                <li>Door-to-door campaigning</li>
                <li>Routine govt administration</li>
              </ul>
            </div>
            
            <div style="background:rgba(229,62,62,0.1); border:1px solid #E53E3E; padding:1rem; border-radius:8px">
              <h3 style="color:#E53E3E; margin-top:0">❌ Prohibited</h3>
              <ul style="padding-left:1rem; color:var(--white); font-size:0.9rem; margin-bottom:0; line-height:1.8">
                <li>Using religion/caste for votes</li>
                <li>Using places of worship for rallies</li>
                <li>Announcing new govt schemes</li>
                <li>Using govt vehicles for campaign</li>
                <li>Campaigning within 48h of polling</li>
              </ul>
            </div>
          </div>
        `
      },
      {
        title: "⭐ Star Campaigners",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">⭐ Star Campaigners</h2>
          <p>A Star Campaigner is a prominent party leader who campaigns across multiple constituencies. They are granted this status to exclude their travel expenses from the local candidate's expenditure limit.</p>
          
          <div class="vs-card" style="margin-top:2rem">
            <h3 style="margin-top:0">The Rules:</h3>
            <ul style="padding-left:1.5rem; color:var(--muted); font-size:0.9rem; margin-bottom:0; line-height:1.8">
              <li>National parties get up to 40 star campaigners.</li>
              <li>State parties get up to 20 star campaigners.</li>
              <li>Their travel costs (flights/choppers) are borne by the party, not the candidate.</li>
              <li>If the candidate is on stage with them, stage setup costs are shared.</li>
              <li>Even star campaigners must follow MCC rules strictly.</li>
            </ul>
          </div>
        `
      },
      {
        title: "💰 Expenditure Limits",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">💰 Election Expenditure</h2>
          <p>Candidates must maintain detailed accounts of election expenses and submit them within 30 days of results. Exceeding the limit results in disqualification.</p>
          
          <table class="vs-table" style="margin-top:2rem; margin-bottom:2rem">
            <tr><th>Election</th><th>Large States</th><th>Small States/UTs</th></tr>
            <tr><td><strong>Lok Sabha</strong></td><td>₹95 Lakh</td><td>₹75 Lakh</td></tr>
            <tr><td><strong>Vidhan Sabha</strong></td><td>₹40 Lakh</td><td>₹28 Lakh</td></tr>
          </table>
          
          <div class="vs-card">
            <h3 style="margin-top:0">How ECI Tracks Spending:</h3>
            <p style="color:var(--muted); font-size:0.9rem; margin-bottom:0">ECI deploys Expenditure Monitoring Teams, Flying Squads, and Video Teams. All political ads in media must be pre-certified and are tracked by the MCMC.</p>
          </div>
        `
      },
      {
        title: "📱 cVIGIL App",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">📱 Report via cVIGIL</h2>
          <p>cVIGIL is the ECI's official mobile app for citizens to report MCC violations in real time.</p>
          
          <div class="timeline" style="margin-top:2rem">
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">Step 1</div>
                <h3>Capture Evidence</h3>
                <p style="margin-bottom:0; color:var(--muted); font-size:0.9rem">Take a photo/video via the app. It auto-tags your GPS location.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">Step 2</div>
                <h3>Select Violation</h3>
                <p style="margin-bottom:0; color:var(--muted); font-size:0.9rem">E.g., Money distribution, liquor, illegal banners, hate speech.</p>
              </div>
            </div>
            <div class="tl-item">
              <div class="tl-dot">📍</div>
              <div class="tl-content">
                <div class="tl-date">Step 3</div>
                <h3>100-Minute Action</h3>
                <p style="margin-bottom:0; color:var(--muted); font-size:0.9rem">Flying Squads respond within 100 minutes. Your identity remains anonymous.</p>
              </div>
            </div>
          </div>
        `
      },
      {
        title: "⚖️ Consequences",
        html: `
          <h2 style="margin-top:0; color:var(--saffron);">⚖️ Consequences of Violations</h2>
          
          <div style="display:flex; flex-direction:column; gap:0.5rem; margin-top:2rem">
            <div style="background:var(--navy-light); padding:1rem; border-radius:4px; border-left:4px solid yellow">
              <strong>Level 1: Warning</strong> - ECI issues formal warning for minor issues.
            </div>
            <div style="background:var(--navy-light); padding:1rem; border-radius:4px; border-left:4px solid orange">
              <strong>Level 2: Notice</strong> - Candidate asked to explain actions formally.
            </div>
            <div style="background:var(--navy-light); padding:1rem; border-radius:4px; border-left:4px solid orangered">
              <strong>Level 3: FIR</strong> - Police case filed for bribery, hate speech.
            </div>
            <div style="background:var(--navy-light); padding:1rem; border-radius:4px; border-left:4px solid red">
              <strong>Level 4: Campaign Ban</strong> - Candidate/Star Campaigner barred from rallies.
            </div>
            <div style="background:var(--navy-light); padding:1rem; border-radius:4px; border-left:4px solid darkred">
              <strong>Level 5: Disqualification</strong> - Election voided, barred for up to 6 years.
            </div>
          </div>
          
          <div class="vs-card" style="margin-top:2rem">
            <h3 style="margin-top:0; color:var(--saffron)">Did You Know?</h3>
            <p style="color:var(--muted); font-size:0.9rem; margin-bottom:0">In the 2024 Lok Sabha elections, ECI seized over ₹4,650 crore in cash, liquor, drugs, and freebies meant to influence voters.</p>
          </div>
        `
      }
    ]
  }
];
"""

with open("c:\\Users\\Vismaya Dinesh Kumar\\Desktop\\election_promptwars\\index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Replace the old LearnModule.data with the new LearnData and update LearnModule logic
old_js_start = html.find("const LearnModule = {")
if old_js_start == -1:
    print("Could not find LearnModule")
    exit(1)

old_js_end = html.find("const QuizModule =", old_js_start)

new_learn_module = """
      const LearnModule = {
        currentModId: 0,
        currentStepIdx: 0,
        init() {
          const m = document.getElementById('learn-menu');
          m.innerHTML = '';
          LearnData.forEach((mod) => {
            const isDone = AppState.get('modulesDone').includes(mod.id);
            m.innerHTML += `<button class="module-btn ${mod.id === 0 ? 'active' : ''}" onclick="LearnModule.load(${mod.id})" id="btn-mod-${mod.id}">
              <span>${mod.title}</span><div class="mod-prog-circle ${isDone ? 'done' : ''}"></div>
            </button>`;
          });
          this.load(0);
        },
        load(modId) {
          this.currentModId = modId;
          this.currentStepIdx = 0;
          document.querySelectorAll('.module-btn').forEach(b => b.classList.remove('active'));
          document.getElementById('btn-mod-' + modId).classList.add('active');
          this.renderStep();
        },
        renderStep() {
          const c = document.getElementById('learn-content');
          const mod = LearnData[this.currentModId];
          const step = mod.steps[this.currentStepIdx];
          const total = mod.steps.length;
          
          let navHtml = `<div class="wizard-nav">`;
          if (this.currentStepIdx > 0) {
            navHtml += `<button class="vs-btn vs-btn--secondary" onclick="LearnModule.prevStep()">← Back</button>`;
          } else {
            navHtml += `<div></div>`;
          }
          
          if (this.currentStepIdx < total - 1) {
            navHtml += `<button class="vs-btn vs-btn--primary" onclick="LearnModule.nextStep()">Next Step →</button>`;
          } else {
            navHtml += `<div style="display:flex; gap:10px">
              <button class="vs-btn vs-btn--secondary" onclick="LearnModule.markDone()">Mark Complete ✓</button>
              <button class="vs-btn vs-btn--primary" onclick="Router.navigate('quiz')">Take Quiz →</button>
            </div>`;
          }
          navHtml += `</div>`;
          
          c.innerHTML = `
            <div style="display:flex; justify-content:space-between; color:var(--muted); font-size:0.85rem; margin-bottom:10px">
              <span>${mod.title}</span>
              <span>Step ${this.currentStepIdx + 1} of ${total}</span>
            </div>
            <div class="wizard-progress">
              <div class="wizard-bar" style="width: ${((this.currentStepIdx + 1) / total) * 100}%"></div>
            </div>
            <div class="wizard-step active" style="min-height: 300px">
              ${step.html}
            </div>
            ${navHtml}
          `;
        },
        nextStep() {
          this.currentStepIdx++;
          this.renderStep();
        },
        prevStep() {
          this.currentStepIdx--;
          this.renderStep();
        },
        markDone() {
          const d = AppState.get('modulesDone');
          if (!d.includes(this.currentModId)) {
            d.push(this.currentModId);
            AppState.set('modulesDone', d);
            document.querySelector(\`#btn-mod-\${this.currentModId} .mod-prog-circle\`).classList.add('done');
            Utils.toast('Module completed!', 'success');
            if (d.length === 6) AppState.awardBadge('Scholar');
          }
        },
        checkAge() {
          const dob = document.getElementById('age-check-input').value;
          if(!dob) return;
          const birthDate = new Date(dob);
          const today = new Date();
          let age = today.getFullYear() - birthDate.getFullYear();
          const m = today.getMonth() - birthDate.getMonth();
          if (m < 0 || (m === 0 && today.getDate() < birthDate.getDate())) {
            age--;
          }
          const res = document.getElementById('age-check-result');
          if (age >= 18) {
            res.textContent = \`✅ You are \${age} years old — Eligible!\`;
            res.style.color = 'var(--green)';
          } else {
            const turn18 = new Date(birthDate.getFullYear() + 18, birthDate.getMonth(), birthDate.getDate());
            res.textContent = \`⏳ You will be eligible on \${turn18.toDateString()}\`;
            res.style.color = 'var(--saffron)';
          }
        },
        castVote(candidateName) {
          document.getElementById('evm-lcd').textContent = 'VOTED';
          document.querySelectorAll('.evm-lamp').forEach(l=>l.classList.remove('on'));
          event.target.nextElementSibling.classList.add('on');
          
          const v = document.getElementById('vvpat-slip');
          document.getElementById('vvpat-name').textContent = candidateName;
          document.getElementById('vvpat-container').style.display = 'block';
          
          setTimeout(() => v.classList.add('show'), 100);
          setTimeout(() => {
            v.classList.remove('show');
            document.getElementById('evm-lcd').textContent = 'READY';
            document.querySelectorAll('.evm-lamp').forEach(l=>l.classList.remove('on'));
          }, 7000);
        },
        startTally() {
          const btn = document.getElementById('btn-start-count');
          btn.disabled = true;
          let r = 1;
          const aVals = [542, 420, 610, 480, 520];
          const bVals = [389, 450, 410, 500, 390];
          let aTot = 0; let bTot = 0;
          
          const intv = setInterval(() => {
            if (r > 5) {
              clearInterval(intv);
              btn.disabled = false;
              btn.textContent = "Restart Count";
              return;
            }
            document.getElementById('tally-round-txt').textContent = \`Round \${r} / 5\`;
            document.getElementById(\`r\${r}-a\`).textContent = aVals[r-1];
            document.getElementById(\`r\${r}-b\`).textContent = bVals[r-1];
            aTot += aVals[r-1]; bTot += bVals[r-1];
            document.getElementById('tot-a').textContent = aTot;
            document.getElementById('tot-b').textContent = bTot;
            r++;
          }, 1500);
        }
      };

"""

# Stitch everything together
new_html = html[:old_js_start] + LEARN_DATA + new_learn_module + html[old_js_end:]

with open("c:\\Users\\Vismaya Dinesh Kumar\\Desktop\\election_promptwars\\index.html", "w", encoding="utf-8") as f:
    f.write(new_html)
print("SUCCESS")
