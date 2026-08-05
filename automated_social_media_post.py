# Automated Social Media Post Scheduler
import schedule
import time
def post_to_twitter():
    print('Post to Twitter')
def post_to_facebook():
    print('Post to Facebook')

def main():
    schedule.every().day.at("10:30").do(post_to_twitter)
    schedule.every().day.at("12:45").do(post_to_facebook)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == '__main__':
    main()