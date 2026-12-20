"""Chapter content, independent of the browser."""
TITLE = 'Little Big Choices'
SCENES = (
    ('A morning among mortals', 'You have two free hours before work. You slept poorly and have not eaten. A friend sends a funny video.', (
        ('Eat, rest briefly, then prepare for work.', 2, 'You protect your health and prepare for a real deadline.'),
        ('Watch videos until work begins.', 0, 'Enjoyment matters, but leaving no time for food or preparation has a cost.'),
        ('Prepare for work immediately, then eat if time remains.', 1, 'Preparation matters; making time for basic needs also supports it.'))),
    ('The ringing crystal', 'A notification demands your attention. Your important assignment is due tomorrow. A neighbor asks for help carrying groceries.', (
        ('Check every notification first.', 0, 'Something that feels urgent is not necessarily important.'),
        ('Silence notifications, help briefly if you can, and reserve time for the assignment.', 2, 'You balance kindness with a meaningful commitment.'),
        ('Ignore everyone and work without a break.', 1, 'Focus helps, but a sustainable plan can leave room for others and yourself.'))),
    ('The last spark', 'You have one hour and little energy. A nonurgent chore, a promised call, and sleep compete for your attention.', (
        ('Finish every chore, even if sleep suffers.', 0, 'Doing more is not always the best use of limited energy.'),
        ('Go to sleep without contacting your friend.', 1, 'Rest matters; a short message can also respect your promise.'),
        ('Send a message to reschedule the call, postpone the chore, and rest.', 2, 'You protect your health, communicate a boundary, and defer a less important task.'))),
    ('An unexpected visitor', 'A friend needs a listening ear. You also have a deadline in 30 minutes. They are safe but upset.', (
        ('Offer a short check-in and arrange a longer conversation after the deadline.', 2, 'Kindness and boundaries can coexist.'),
        ('Drop the deadline without considering consequences.', 1, 'Helping is valuable, but consider whether both needs can be met.'),
        ('Dismiss your friend without explanation.', 0, 'A respectful boundary can preserve both your time and the relationship.'))),
)
