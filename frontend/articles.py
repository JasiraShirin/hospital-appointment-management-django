"""Health articles shown on the Blog page and the home page."""

ARTICLES = [
    {
        'slug': 'monsoon-health-guide',
        'title': 'Monsoon Health Guide: Staying Safe from Dengue, Fever and Stomach Infections',
        'date': '18 Jun 2026',
        'category': 'Seasonal Health',
        'image': 'img/blog1.jpg',
        'thumb': 'img/blog-sidebar2.jpg',
        'excerpt': 'The rains bring relief from the heat, but also mosquitoes, contaminated water and infections. Here is how to keep your family safe.',
        'sections': [
            {
                'heading': 'Why the monsoon needs extra care',
                'paragraphs': [
                    'Every year, as the monsoon arrives in Kerala, hospitals see a rise in viral fever, dengue, leptospirosis, typhoid and stomach infections. Stagnant water around our homes becomes a breeding ground for mosquitoes, and flooded streets and contaminated drinking water spread germs quickly.',
                    'The damp, humid weather also makes skin and fungal infections more common, especially in children and the elderly. The good news is that most of these illnesses can be prevented with a few simple habits.',
                ],
            },
            {
                'heading': 'Simple steps to stay healthy',
                'tips': [
                    'Do not let water collect in buckets, flower pots, coconut shells, discarded tyres or air-cooler trays. Empty and dry them at least once a week.',
                    'Use mosquito nets or repellents, and wear full-sleeved clothes in the morning and evening.',
                    'Drink only boiled or filtered water, and eat freshly cooked, hot food. Avoid cut fruits and open street food during the rains.',
                    'Wash your hands with soap before meals and after using the toilet.',
                    'Avoid walking barefoot or wading through flood water, and keep your feet clean and dry.',
                ],
            },
            {
                'quote': 'Fever during the monsoon should never be ignored. An early consultation makes recovery faster and much safer.',
            },
            {
                'heading': 'When should you see a doctor?',
                'paragraphs': [
                    'Please consult a doctor if fever lasts for more than two days, or if it comes with severe body ache, rash, persistent vomiting, bleeding from the gums, or extreme weakness. Children, pregnant women and senior citizens should be seen early.',
                    'Avoid taking antibiotics or painkillers on your own. The wrong medicine can hide symptoms or cause harm. You can book an appointment with a General Physician at Mediplus online and avoid the wait at the OPD counter.',
                ],
            },
        ],
    },
    {
        'slug': 'diabetes-checkup-guide',
        'title': 'Diabetes in India: Early Signs and Why Regular Check-ups Matter',
        'date': '10 Nov 2026',
        'category': 'Lifestyle & Prevention',
        'image': 'img/blog2.jpg',
        'thumb': 'img/blog-sidebar3.jpg',
        'excerpt': 'India has one of the largest populations of people living with diabetes. Knowing the early signs can help you act in time.',
        'sections': [
            {
                'heading': 'A silent condition',
                'paragraphs': [
                    'India has one of the largest numbers of people living with diabetes in the world. The difficult part is that type 2 diabetes often develops quietly. Many people live with high blood sugar for years before it is detected, by which time it may already be affecting the eyes, kidneys, nerves or heart.',
                ],
            },
            {
                'heading': 'Early signs you should not ignore',
                'tips': [
                    'Feeling very thirsty and passing urine more often than usual, especially at night.',
                    'Feeling tired all the time, even after a full night of sleep.',
                    'Unexplained weight loss or constant hunger.',
                    'Blurred vision.',
                    'Cuts and wounds that heal slowly, or frequent infections.',
                    'Tingling or numbness in the hands and feet.',
                ],
            },
            {
                'heading': 'Who should get tested, and how often?',
                'paragraphs': [
                    'Adults should get their blood sugar checked at least once a year from the age of 30 to 35. If you have a family history of diabetes, are overweight, have high blood pressure, or have a sedentary job, start earlier. Two simple blood tests, fasting blood sugar and HbA1c, give a clear picture of your sugar levels.',
                ],
            },
            {
                'quote': 'Diabetes caught early can be controlled well. Most serious complications are preventable with regular check-ups and a healthy routine.',
            },
            {
                'heading': 'Small changes to our daily food and routine',
                'paragraphs': [
                    'You do not have to give up your favourite food. Eat smaller portions of rice, add more vegetables, dal and sprouts to your plate, and try millets such as ragi in place of refined flour. Limit sweets, fried snacks and sugary tea or coffee. A brisk walk of 30 minutes on most days makes a real difference.',
                    'If you have any of the symptoms above, or it has been a while since your last check-up, book an appointment with one of our doctors today.',
                ],
            },
        ],
    },
    {
        'slug': 'book-appointment-online',
        'title': 'How to Book Your Doctor Appointment Online at Mediplus',
        'date': '20 Dec 2026',
        'category': 'Patient Guide',
        'image': 'img/blog3.jpg',
        'thumb': 'img/blog-sidebar1.jpg',
        'excerpt': 'Skip the queue at the OPD counter. Book your visit in a few simple steps from your phone or computer.',
        'sections': [
            {
                'heading': 'Appointments made simple',
                'paragraphs': [
                    'Waiting in a long queue just to get a token is a thing of the past. With Mediplus online booking, you choose your doctor and preferred date from home, and our team confirms your visit.',
                ],
            },
            {
                'heading': 'Book in four easy steps',
                'tips': [
                    'Open the Doctors page and choose the specialist you want to consult.',
                    'Click Book Appointment.',
                    'Enter your name, email and mobile number, select the doctor and your preferred date, and briefly mention your health concern.',
                    'Submit the form. Our team will call you on your mobile number to confirm your appointment.',
                ],
                'ordered': True,
            },
            {
                'heading': 'What to bring on the day',
                'paragraphs': [
                    'Please carry a photo ID, any previous prescriptions, test reports and scans related to your problem, and your health insurance card if you plan to use cashless facility. Try to reach the hospital 15 minutes before your confirmed time.',
                    'Our OPD is open Monday to Saturday from 9:00 AM to 8:00 PM, and on Sundays from 9:00 AM to 1:00 PM. For emergencies, our team is available 24 hours a day, 7 days a week.',
                ],
            },
        ],
    },
]


def get_article(slug):
    for a in ARTICLES:
        if a['slug'] == slug:
            return a
    return None
