"""Email API views."""
import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .services import email_service


@method_decorator(csrf_exempt, name='dispatch')
class SendEmailView(View):
    """View for sending emails via SendPost."""

    def get(self, request):
        """Health check endpoint."""
        return JsonResponse({'message': 'SendPost Django Example API'})

    def post(self, request):
        """Send an email."""
        try:
            data = json.loads(request.body)

            to = data.get('to')
            subject = data.get('subject')
            html_body = data.get('htmlBody')
            text_body = data.get('textBody')

            if not all([to, subject, html_body]):
                return JsonResponse({
                    'success': False,
                    'error': 'Missing required fields: to, subject, htmlBody'
                }, status=400)

            result = email_service.send_email(
                to=to,
                subject=subject,
                html_body=html_body,
                text_body=text_body
            )

            if result['success']:
                return JsonResponse({
                    'success': True,
                    'messageId': result['message_id']
                })
            else:
                return JsonResponse({
                    'success': False,
                    'error': result['error']
                }, status=500)

        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Invalid JSON in request body'
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)
