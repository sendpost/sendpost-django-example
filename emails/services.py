"""SendPost Email Service for Django."""
import sendpost_python_sdk
from sendpost_python_sdk.api import EmailApi
from sendpost_python_sdk.models import EmailMessageObject, EmailAddress, Recipient
from django.conf import settings
import re
import logging

logger = logging.getLogger(__name__)


class SendPostEmailService:
    """Service class for sending emails via SendPost API."""

    def __init__(self):
        self.configuration = sendpost_python_sdk.Configuration(
            host="https://api.sendpost.io/api/v1"
        )
        self.configuration.api_key['subAccountAuth'] = settings.SENDPOST_API_KEY
        self.from_email = settings.SENDPOST_FROM_EMAIL
        self.from_name = settings.SENDPOST_FROM_NAME

    def send_email(
        self,
        to,
        subject,
        html_body,
        text_body=None,
        from_email=None,
        from_name=None,
        groups=None,
        track_opens=True,
        track_clicks=True,
        custom_fields=None,
    ):
        """
        Send an email using SendPost API.

        Args:
            to: Email address (str) or list of recipients
            subject: Email subject
            html_body: HTML email body
            text_body: Plain text email body (optional)
            from_email: Sender email (optional, uses default)
            from_name: Sender name (optional, uses default)
            groups: List of groups for email classification
            track_opens: Enable open tracking
            track_clicks: Enable click tracking
            custom_fields: Dict of custom fields for personalization

        Returns:
            dict: {'success': bool, 'message_id': str or None, 'error': str or None}
        """
        try:
            with sendpost_python_sdk.ApiClient(self.configuration) as api_client:
                email_message = EmailMessageObject()

                # Set sender
                email_message.var_from = EmailAddress(
                    email=from_email or self.from_email,
                    name=from_name or self.from_name
                )

                # Handle recipients
                if isinstance(to, str):
                    recipients = [Recipient(email=to)]
                elif isinstance(to, list):
                    recipients = []
                    for recipient in to:
                        if isinstance(recipient, str):
                            recipients.append(Recipient(email=recipient))
                        elif isinstance(recipient, dict):
                            recipients.append(Recipient(
                                email=recipient.get('email'),
                                name=recipient.get('name'),
                                custom_fields=recipient.get('customFields') or custom_fields
                            ))
                        else:
                            recipients.append(recipient)
                else:
                    recipients = [Recipient(email=to)]

                email_message.to = recipients
                email_message.subject = subject
                email_message.html_body = html_body
                email_message.text_body = text_body or self._html_to_text(html_body)
                email_message.track_opens = track_opens
                email_message.track_clicks = track_clicks

                if groups:
                    email_message.groups = groups if isinstance(groups, list) else [groups]

                response = EmailApi(api_client).send_email(email_message)[0]

                logger.info(f"Email sent successfully: {response.message_id}")
                return {
                    'success': True,
                    'message_id': response.message_id,
                    'data': response
                }

        except sendpost_python_sdk.exceptions.ApiException as e:
            logger.error(f"SendPost API error: {e.status} - {e.body}")
            return {
                'success': False,
                'message_id': None,
                'error': f"API Error {e.status}: {e.body}"
            }
        except Exception as e:
            logger.error(f"SendPost error: {str(e)}")
            return {
                'success': False,
                'message_id': None,
                'error': str(e)
            }

    def _html_to_text(self, html):
        """Convert HTML to plain text."""
        text = re.sub(r'<[^>]+>', '', html)
        text = text.replace('&nbsp;', ' ')
        text = text.replace('&amp;', '&')
        text = text.replace('&lt;', '<')
        text = text.replace('&gt;', '>')
        return text.strip()


# Singleton instance
email_service = SendPostEmailService()
