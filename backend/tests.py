import tempfile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth.hashers import make_password
from django.core.files.uploadedfile import SimpleUploadedFile

from .models import userdata, doctor
from frontend.models import appointments, contacts


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class SiteSmokeTests(TestCase):
    def setUp(self):
        self.doc = doctor.objects.create(
            name='Dr Test', specialization='Cardio', email='d@x.com', phone='1',
            address='a', available_daysandtime='Mon', biography='b', education='e',
            image=SimpleUploadedFile('x.jpg', b'x', content_type='image/jpeg'))
        userdata.objects.create(name='admin', email='a@x.com', password=make_password('pw'))

    def test_public_pages(self):
        for n in ('index', 'doctors', 'services', 'contact', 'appointment'):
            self.assertEqual(self.client.get(reverse(n)).status_code, 200, n)

    def test_blog_articles(self):
        from frontend.articles import ARTICLES
        self.assertRedirects(self.client.get(reverse('blog')), reverse('article', args=[ARTICLES[0]['slug']]))
        for a in ARTICLES:
            self.assertContains(self.client.get(reverse('article', args=[a['slug']])), a['title'])
        self.assertEqual(self.client.get('/blog/nope').status_code, 404)

    def test_book_appointment(self):
        r = self.client.post(reverse('appointment'), {
            'name': 'P', 'email': 'p@x.com', 'phone': '9', 'doctor': self.doc.id,
            'date': '2030-01-02', 'message': 'hi'})
        self.assertContains(r, 'booked successfully')
        self.assertEqual(appointments.objects.count(), 1)

    def test_book_appointment_invalid(self):
        r = self.client.post(reverse('appointment'), {'name': 'P', 'doctor': 999, 'date': 'bad'})
        self.assertContains(r, 'Please')
        self.assertEqual(appointments.objects.count(), 0)

    def test_contact(self):
        r = self.client.post(reverse('contact'), {
            'name': 'P', 'email': 'p@x.com', 'subject': 's', 'phone': '9', 'message': 'm'})
        self.assertContains(r, 'sent successfully')
        self.assertEqual(contacts.objects.count(), 1)

    def test_admin_requires_login_then_works(self):
        for n in ('dashboard', 'viewdoctors', 'list', 'appointments', 'doctor'):
            self.assertRedirects(self.client.get(reverse(n)), reverse('login'), msg_prefix=n)
        bad = self.client.post(reverse('login'), {'name': 'admin', 'password': 'no'})
        self.assertContains(bad, 'Invalid username')
        self.client.post(reverse('login'), {'name': 'admin', 'password': 'pw'})
        for n in ('dashboard', 'viewdoctors', 'list', 'appointments', 'doctor'):
            self.assertEqual(self.client.get(reverse(n)).status_code, 200, n)
        self.assertEqual(self.client.get(reverse('edit', args=[self.doc.id])).status_code, 200)
        self.assertEqual(self.client.get(reverse('doctordetailsfull', args=[self.doc.id])).status_code, 200)
        self.assertEqual(self.client.get(reverse('edit', args=[999])).status_code, 404)
        self.client.get(reverse('logout'))
        self.assertRedirects(self.client.get(reverse('dashboard')), reverse('login'))

    def test_register_hashes_password(self):
        self.client.post(reverse('register'), {'name': 'new', 'email': 'n@x.com', 'password': 'secret1'})
        stored = userdata.objects.get(name='new').password
        self.assertNotEqual(stored, 'secret1')
        self.assertTrue(stored.startswith('pbkdf2_'))
        self.client.post(reverse('login'), {'name': 'new', 'password': 'secret1'})
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)

    def test_wrong_and_empty_password_rejected(self):
        for pw in ('wrong', ''):
            r = self.client.post(reverse('login'), {'name': 'admin', 'password': pw})
            self.assertContains(r, 'Invalid username')

    def test_legacy_plaintext_password_is_upgraded_on_login(self):
        userdata.objects.create(name='old', email='o@x.com', password='plain123')
        self.client.post(reverse('login'), {'name': 'old', 'password': 'plain123'})
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertTrue(userdata.objects.get(name='old').password.startswith('pbkdf2_'))
