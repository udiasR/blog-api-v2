from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from apps.blog.models import Comment
from smtplib import SMTPException



@shared_task(
        name="send_new_comment_email", 
        autoretry_for=(SMTPException, ConnectionError),
        retry_backoff=True,
        max_retries=3,
)
def send_new_comment_email(comment_id: int) -> None:
    """ It sends one email to the author of the post """

    comment: Comment = Comment.objects.get(id=comment_id)

    post = comment.post
    user = comment.post.author

    send_mail(
        subject= f'New comment on "{post.title}"',
        message=f"{comment.author.first_name} {comment.author.last_name} \n comment: comment/body",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )