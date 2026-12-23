/* ---------- banter ----------
   Who can say it: '' anyone, a name, '@' a class, '~' a people, '#' a trait, '!sk' bones, '!ret' back from the dead.
   Lines go back and forth between the two. A line that starts with * is something they do.
   Nothing is repeated until the rest of what could be said has had its turn; the order is remembered between visits. */
const BD=[
/* ---------- a new age, and the strong feeling of having done all this before ---------- */
['belger','coyeen',['Have we met?','Every morning, Belger.','No. Before. Long before.','*Coyeen checks her pockets, just in case*'],'age'],
['coyeen','belger',['I have stolen this exact spoon before.','That is not possible. It is a new spoon.','Then why do I know it squeaks?','*it squeaks*'],'age'],
['belger','vinarius',['I dreamed of this hall. The roof leaked by the third pillar.','*drip*','The bear remembers too.'],'age'],
['vinarius','belger',['The trees here are young.','So?','I remember them old.','*Belger looks at the saplings for a long time*'],'age'],
['mechy','belger',['I have already built this.','Built what?','Whatever I am about to build. I have the blueprints in my head and I do not remember drawing them.'],'age'],
['belger','mechy',['Do your gadgets ever feel familiar?','Constantly. I keep reaching for a spanner I have not bought yet.'],'age'],
['wynn','belger',['The arm went straight to the third drawer.','What is in the third drawer?','Nothing yet. It is waiting.'],'age'],
['wynn','coyeen',['The pact says "again".','Again what?','Just "again". It is underlined twice.'],'age'],
['coyeen','wynn',['Does the arm remember the last age?','It is sulking. So, yes.'],'age'],
['vinarius','mechy',['Have you seen the bell?','I have heard it. In my sleep. Nine times.','*the cups on the table rattle, very slightly*'],'age'],
['mechy','vinarius',['Statistically we cannot have done this before.','Statistics have never met a bell.'],'age'],
['coyeen','vinarius',['I know where the secret door is.','There is no secret door in a new hall.','*Coyeen leans on a wall. It opens.*'],'age'],
['phideus','belger',['You hold your shield too low.','You told me that already.','When?','I am not sure. But you did. And I fixed it. And then I forgot.'],'age'],
['belger','phideus',['Lesson one again?','Lesson one is always again.','*writes "again" on his hand*'],'age'],
['phideus','coyeen',['Forty-one fights I lost. Then I won one.','I know. You told me.','I have never told anyone that.','*long pause*'],'age'],
['coyeen','phideus',['Teach me the disarm.','I taught you the disarm.','When?','Some other year. You were better at it then.'],'age'],
['phideus','mechy',['I have a sense we were friends.','We are friends.','No, I mean we were friends BEFORE. Then we met. Then we were friends again.'],'age'],
['vinarius','phideus',['Gerald has grown back.','Who is Gerald?','The moss. On Belger\'s shield. You have met him. Twice.'],'age'],
['wynn','phideus',['Your goatee. I remember it shorter.','I have never trimmed it.','Then it remembers too.'],'age'],
['belger','wynn',['Are we cursed?','Not cursed. Repeated. Different paperwork.'],'age'],
['coyeen','mechy',['Bet you a gold piece the first gate is goblins.','*it is goblins*','How did you know?','How did YOU not?'],'age1'],
['mechy','coyeen',['I found my old notes.','From when?','From now. They are in my handwriting and they warn me about a lich.'],'age1'],
['belger','coyeen',['The banner has a star on it.','So someone did something great.','Was it us?','*nobody answers. Everybody looks at the star.*'],'age'],
['vinarius','wynn',['Do you remember dying?','Which time?','*the fire goes quiet*'],'age3'],
['mechy','phideus',['This is our third time through.','Fourth.','You counted?','I always count. Forty-one, remember?'],'age3'],
['belger','coyeen',['Same gate. Same goblin. He waved at me.','Did you wave back?','It felt rude not to.'],'age3'],
['coyeen','belger',['You are stronger than a new recruit should be.','I woke up knowing the weight of the hammer.','*lifts it with one hand. Looks at the hand.*'],'vet'],
['phideus','belger',['Your stance. Where did you learn it?','From you.','I have not taught you yet.','You will. You did.'],'vet'],
['belger','phideus',['The heir has her mother\'s swing.','I know. I trained her mother.','Did you?','Somebody did. It felt like me.'],'heir'],
['coyeen','vinarius',['Everything costs more this age.','Everything pays more too.','Then why do my pockets feel lighter?','*looks at Coyeen\'s pockets. They are full of other people\'s things.*'],'iron'],
['mechy','wynn',['The sky has opinions this age.','*thunder*','See?'],'storm'],
['vinarius','belger',['Ash in the wind.','From what?','From last time.'],'ash'],
['wynn','belger',['The graves are restless this age.','Ours?','Not yet. They are only practicing.'],'grave'],
['coyeen','phideus',['Every boss has a crown this age.','Do they?','Metaphorically. I will steal one anyway.'],'crown'],
/* Belger and Coyeen */
['belger','coyeen',['Where is my shield?','Define "my".','*points at the shield behind you*','Ah. That shield. I was guarding it.']],
['coyeen','belger',['I have never stolen from a friend.','You are wearing my belt.','I have never been CAUGHT stealing from a friend.']],
['belger','coyeen',['I swore an oath.','Was it "ow"? I heard "ow".']],
['coyeen','belger',['Heads, you clean the pots. Tails, also you.','That seems fair. I trust the coin.','*looks almost guilty*']],
['belger','coyeen',['You could simply knock.','I did knock. On the inside.']],
['coyeen','belger',['Do you ever lie?','Once. I said I liked your stew.','*sets down spoon*']],
['belger','coyeen',['Somebody has replaced my hammer with a turnip.','And you only just noticed?','It did better damage.']],
['coyeen','belger',['I got you a present.','This has another man\'s name on it.','It was his favorite!']],
/* Belger and Vinarius */
['belger','vinarius',['What is this tea?','Bark.','Which bark?','*looks at the missing table leg*']],
['vinarius','belger',['You water your boots?','You said everything grows if you care for it.','*weeps softly*']],
['belger','vinarius',['Is the bear still in there? Right now?','The bear is always in there.','Does it know about my sandwich?','It knows.']],
['vinarius','belger',['There is moss on your shield.','I can clean it.','You will do no such thing. His name is Gerald.']],
['belger','vinarius',['I had a splinter.','I had a forest.']],
/* Belger and Mechy */
['mechy','belger',['I improved your hammer.','It is ticking.','Yes.','*puts it outside, very slowly*']],
['belger','mechy',['Are the goggles for aiming?','They are for looking like I am aiming.']],
['mechy','belger',['Stand there and hold this apple.','On my head?','Who said anything about your head?']],
['belger','mechy',['Your arrow went around a corner.','It had somewhere to be.']],
['mechy','belger',['If I banish you, it only lasts four seconds.','Why are you telling me this?','No reason.']],
/* Belger and Wynn */
['wynn','belger',['The arm likes you.','It is holding my beard.','That is how it likes people.']],
['belger','wynn',['Have you tried an oath instead of a contract?','What is the difference?','I could read mine.']],
['wynn','belger',['Do not shake that hand.','It seemed rude not to.','Count your fingers.']],
['belger','wynn',['What does the arm eat?','Yesterday? Your gloves.']],
/* Coyeen and Vinarius */
['coyeen','vinarius',['Your crown is leaves.','So is yours, in a hundred years.']],
['vinarius','coyeen',['You picked my flowers.','I picked your LOCK. The flowers were behind it.']],
['coyeen','vinarius',['Bet you five gold that plant cannot talk.','It says you do not have five gold.']],
['vinarius','coyeen',['In my day we earned our gold.','In your day gold was a kind of rock.','It is still a kind of rock.']],
['coyeen','vinarius',['Could the bear pick a lock?','The bear does not see a lock. The bear sees a door with a short future.']],
/* Coyeen and Mechy */
['mechy','coyeen',['I put a trap on my bag.','I know. Very nice. I put it back better.']],
['coyeen','mechy',['Teach me the curving shot.','You throw it, and then you are right.']],
['mechy','coyeen',['Are those dice loaded?','Of course not. They are emotionally supported.']],
['coyeen','mechy',['What do the goggles do?','Watch. *pulls them down* Now it is darker.']],
['mechy','coyeen',['You rolled a one.','I rolled a very short six.']],
/* Coyeen and Wynn */
['coyeen','wynn',['Can I see the contract?','You want to steal it.','I want to steal it FOR you.']],
['wynn','coyeen',['The arm caught you in my pocket.','We were holding hands.','It says you have cold fingers.']],
['coyeen','wynn',['Cards?','The arm cheats.','Then it is on my team.']],
['wynn','coyeen',['Six fans of knives. Five knives each. Where do you keep them?','Do you want the answer or do you want to sleep?']],
/* Vinarius and Mechy */
['vinarius','mechy',['That bow was a tree.','And now it is a tree with ambition.']],
['mechy','vinarius',['Is there an arrow for dandelions?','Yes. It is called leaving them alone.']],
['vinarius','mechy',['When I was your age I had a goat.','What happened to the goat?','*stares into the fire for some time*']],
['mechy','vinarius',['Hold still, there is a bird in your beard.','That is Philippa. She pays rent.']],
/* Vinarius and Wynn */
['vinarius','wynn',['I could make a poultice for the arm.','It just shook its head. Can arms do that?','That one can.']],
['wynn','vinarius',['What do you dream about, as the bear?','Salmon.','And as yourself?','Salmon.']],
['vinarius','wynn',['Sign nothing you have not read.','Thank you. Where were you eleven years ago?','Reading.']],
/* Mechy and Wynn */
['mechy','wynn',['Who wins, you or a wizard?','*cuts the question in half*']],
['wynn','mechy',['Your arrows say things when they go past.','Good things?','One of them apologized.']],
['mechy','wynn',['I could banish the arm.','For four seconds.','Four very nice seconds.','*the arm makes a rude gesture*']],
['wynn','mechy',['Everything you own glows.','Not true. The socks only hum.']],
/* Phideus and everybody */
['phideus','belger',['Your shield has a name?','Margaret.','Mine has forty-one.']],
['belger','phideus',['Do you ever miss it? The hair?','It was brave hair. It went first.']],
['phideus','belger',['You block with your face.','It is a strong face.','It is a FLAT face, now.']],
['belger','phideus',['I swore an oath to protect you.','I swore an oath to fix your footwork. We are both tired.']],
['coyeen','phideus',['I can see my cards in your head.','So can everybody else.','*slowly folds*']],
['phideus','coyeen',['You stand like a man about to leave.','I AM a man about to leave.','Good stance for it.']],
['coyeen','phideus',['Forty-one wins? Who was holding the bets?','Why?','No reason. Who, though?']],
['vinarius','phideus',['Nothing grows up there at all?','Do not try.','*already holding a seed*']],
['phideus','vinarius',['Does the bear keep its guard up?','The bear does not need a guard.','EVERYBODY needs a guard.']],
['vinarius','phideus',['My knee says rain.','Mine says snow.','*both look out of the window, very seriously*']],
['mechy','phideus',['Your head keeps blinding me when I aim.','That is called an advantage.','For WHO?']],
['phideus','mechy',['In my day an arrow went straight.','In your day, so did everyone\'s back.']],
['mechy','phideus',['I made you a helmet.','No.','It is see-through.','...No.']],
['phideus','wynn',['Your left hand drops when you swing.','That is not my left hand.','Tell it to keep its guard up.']],
['wynn','phideus',['The arm wants to stroke the goatee.','It may ask politely.','*it asks politely*']],
['phideus','wynn',['Is that a sword or a door?','Yes.']],
['phideus','',['You hold that fork like an amateur.','It is SOUP.','Then why do you have a fork?']],
/* any two */
['','',['Is there soup?','There is always soup.','Is it the same soup?','It is ALWAYS the same soup.']],
['','',['You snore.','I am told it is heroic.','By whom?','I tell myself. Between snores.']],
['','',['Who moved my boots?','They moved themselves. They were tired.']],
['','',['Cards later?','You still owe me from last time.','I paid you in friendship.','I could not spend it.']],
['','',['What will you do with your share?','Boots. Then more boots.','You have two feet.','For now.']],
['','',['The roof is leaking again.','It adds character.','It added it to my bed.']],
['','',['Think we will make the next rank?','I think we will make breakfast first.']],
['','',['You saved me back there.','You would have done it louder.']],
['','',['Ever been afraid of a gate?','Every one. I go in anyway.','Me too. I just scream first.']],
['','',['Did you hear the bell?','No. And neither did you.']],
['','',['My blade needs an edge.','So do your jokes.']],
['','',['What was the plan back there?','There was a plan?']],
['','',['That thing had eleven eyes.','Twelve.','One was mine, looking at it.']],
['','',['I am on a diet.','That is your third pie.','It is a pie diet.']],
['','',['Why do dungeons always have so many barrels?','Pickles.','Monsters like pickles?','Who does not like pickles?']],
['','',['Do you think goblins have a tavern?','Do you think they talk about us?','"The tall ones took my spoon again."']],
['','',['I named my weapon.','What did you name it?','Please.','Why?','So I can say it before I hit them.']],
['','',['I have a good feeling about tomorrow.','You said that yesterday.','Yesterday I was lying.']],
['','',['Was that your stomach or a wolf?','Can it be both?']],
['','',['There is a rat in the pantry.','That is the cook.','There is a small cook in the pantry.']],
['','',['I counted the treasure.','And?','Then I counted who was watching.']],
['','',['Do you ever think about retiring?','To do what?','Sitting.','We are sitting.','*looks around* I have made it.']],
['','',['The guildmaster looked worried.','That is just their face.']],
['','',['You have something on your chin.','Is it blood?','It is gravy.','Then mind your own business.']],
['','',['I nearly had that one.','You were unconscious.','I was luring it in.']],
['','',['How do you stay so calm in a fight?','I have already decided I am not there.']],
['','',['I dreamed I was a door.','How was it?','People kept walking out on me.']],
['','',['Somebody drew a mustache on the portrait of the founder.','It suits her.']],
['','',['You fight like my grandmother.','Thank you. She sounds tough.','Banned from two kingdoms.']],
['','',['What is the fastest way out of a dungeon?','Owing it money.']],
['','',['I do not trust that chair.','Why?','It was not here yesterday.','*moves to the floor*']],
['','',['Are we the good ones?','We have a banner. You cannot have a banner and be bad.','Everyone has a banner.','Eat your soup.']],
['','',['Would you take an arrow for me?','Where?','From the quiver. I am out.']],
['','',['I found a tooth in the bread.','Whose?','It is bigger than mine.','*both put down the bread*']],
['','',['Tell me a secret.','I have never read the guild rules.','There are RULES?']],
['','',['The floor is sticky.','That is the good ale.','And the bad ale?','That goes through the floor.']],
['','',['Do you want the last sausage?','No, you have it.','No, you.','*the sausage is gone*']],
['','',['Why is it always spiders?','Once it was bats.','And what were the bats holding?','...Spiders.']],
['','',['I wrote a poem about the battle.','Does it rhyme?','It rhymes "axe" with "my back, it cracks".','Read it.']],
['','',['How many stairs was that?','I stopped counting when my knee started.']],
['','',['Could you beat a dragon?','At what?','Cards.','Easily. They cannot hold them.']],
/* classes and peoples */
['@wizard','',['I have read four thousand books.','Name one.','*sweats* The... big one.']],
['@wizard','',['Who used my spellbook as a plate?','It was flat.','It was OPEN.','It was flat and interesting.']],
['','@wizard',['Can you light the fire?','I studied nine years to bend the sky itself.','So, yes?','*lights the fire, quietly*']],
['@sorcerer','@wizard',['I was born with it.','I was born with a nose. I do not make it my whole personality.']],
['@bard','',['Would you like to hear a song?','Is it the one about you?','They are all the one about me.']],
['@bard','',['What rhymes with "disembowel"?','Trowel.','You have done this before.']],
['','@bard',['Play something sad.','*plays the bill*']],
['@barbarian','',['I have an idea.','Does it involve hitting?','I have no ideas.']],
['@barbarian','',['My axe is called Diplomacy.','Does it work?','Everyone stops arguing.']],
['','@barbarian',['You broke the door.','It was closed.','It had a handle.','Now it has a window.']],
['@monk','',['The wise one owns nothing.','You owe me nine gold.','The wise one owns nothing.']],
['@monk','',['I have achieved inner silence.','You hum when you eat.','That is the silence leaving.']],
['@cleric','',['Bless you.','I did not sneeze.','It was a general concern.']],
['@cleric','',['When did you last wash that wound?','Which wound?','*sighs in holy*']],
['@paladin','@rogue',['Return the collection plate.','It was a donation.','FROM you, not TO you.']],
['@knight','',['I have not taken this armor off in nine days.','We know.','How?','We KNOW.']],
['@knight','',['A knight never retreats.','You ran past me.','I was attacking the exit.']],
['@ranger','',['I can hear a twig snap at half a mile.','Then why did I have to call you for supper four times?','Supper does not snap.']],
['@druid','',['The trees are talking about you.','What are they saying?','Mostly "ow". You sat on one.']],
['@artificer','',['It is perfectly safe.','Your eyebrows are gone.','It is perfectly safe NOW.']],
['@artificer','',['I made a spoon that stirs itself.','Why is it screaming?','It is a very good spoon.']],
['@warlock','',['My patron says hello.','Say hello back.','You should not have done that.']],
['@warden','',['I carried a boulder up here.','Why?','It looked lonely.']],
['@rogue','',['Is this your purse?','Yes! Thank you!','It was a question. I have nine of them.']],
['~dwarf','',['This ale is weak.','That is the washing water.','Then your washing is weak.']],
['~dwarf','~elf',['You have no beard.','You have nothing else.']],
['~elf','',['I am two hundred and six.','You spilled soup on yourself.','I have been doing it for two hundred years.']],
['~halfling','',['Second supper?','We just had second supper.','Then this is the first supper of tomorrow.']],
['~orc','',['My mother sent socks.','That is sweet.','They are somebody else\'s socks. She won them.']],
['~gnome','',['I can see right up your nose from here.','Is it bad?','There is room for a lodger.']],
['~drake','',['*hiccups*','*pats out the tablecloth* Again?','Sorry. It was the peppers.']],
['~cat','',['*slowly pushes your mug off the table*','Why?','It was there.']],
['~cat','~drake',['I was cold.','You are sitting on me.','And now I am not cold.']],
['~giant','',['Is it raining up there?','Every time, somebody asks. Every time.','...Is it?','...A little.']],
['~wrt','',['What is "sleep"?','You lie down and stop.','For how long?','Until somebody shouts.','That is also my job.']],
['~ember','',['People see horns and they assume things.','What things?','That I will not help them move furniture. I love furniture.']],
/* traits */
['#greedy','',['If we sold the table, we would have table money.','Where would we sit?','On the table money.']],
['#careful','',['I brought a spare rope.','For the rope?','And a spare for that.']],
['#brave','',['I ran at it with my eyes closed.','Why closed?','So I could not see how brave I was being.']],
['#hothead','',['I am calm.','The mug is bent.','It STARTED it.']],
['#lucky','',['A roof tile missed me this morning.','Lucky.','It hit the man who was trying to rob me.']],
['#mentor','',['When I was young we fought uphill.','In a dungeon?','They were very steep dungeons.']],
/* the dead and the formerly dead */
['!sk','',['*drinks*','*looks at the puddle under the chair*','It is the thought that counts.']],
['!sk','',['I have lost weight.','You have lost everything.','And I feel LIGHTER.']],
['!sk','',['Do I look pale to you?','I am not answering that.']],
['','!sk',['Are you cold?','I do not have the skin for it.']],
['!sk','',['Somebody at the market screamed.','What did you do?','Asked the price of eggs.','They gave me the eggs.']],
['!sk','@cleric',['Do not.','I was not going to.','You were holding the holy water.','I was THIRSTY.']],
['!sk','!sk',['Nice ribs.','Thank you. I grew them myself.']],
['!sk','',['A dog followed me home.','That is sweet.','It has my shin.']],
['!sk','',['Knock knock.','Who is there?','That was just me sitting down.']],
['!ret','',['I have been to the other side.','What is it like?','Long queue.']],
['!ret','',['I saw your grandmother.','What did she say?','Sit up straight.','*sits up straight*']],
['','!ret',['How much did we pay to get you back?','Enough that I am not allowed to choose the wine.']],
];
/* said alone. the middle part is when it fits */
const BS=[
['belger','age','I knew which floorboard creaked before I stepped on it.'],['belger','age','*salutes a banner. Is not sure why. Salutes it again.*'],['belger','age','I have guarded this door before. I am almost certain the door remembers me.'],['belger','age1','The first gate. I know this one. I know the smell of it.'],['belger','age','Is it strange that I miss people I have never met?'],
['coyeen','age','I already know where everything valuable is. That is not a skill. That is a haunting.'],['coyeen','age','*picks a lock before it is built*'],['coyeen','age','Deja vu is just your memory stealing from you. I respect it.'],['coyeen','age1','I have a strong feeling I owe somebody money. From a previous life.'],['coyeen','age','Same rivals. Same smug faces. New hats.'],
['vinarius','age','The seasons turned all the way around and came back as the first one.'],['vinarius','age','Gerald has regrown. He looks at me as if we have been through something.'],['vinarius','age','The bear is calm. The bear has done this before.'],['vinarius','age1','Plant it again. It always comes up again.'],['vinarius','age3','I have stopped counting the ages. The rings in the trees count them for me.'],
['mechy','age','I have a blueprint for a thing that does not exist yet, in my handwriting, with a coffee stain I have not spilled yet.'],['mechy','age','*opens a toolbox. Every tool is already exactly where she would have put it.*'],['mechy','age','If time is a loop, I would like to file a complaint with the engineer.'],['mechy','age1','I am going to build it better this time. Whatever it was.'],['mechy','age3','Loop number three. I brought a notebook. It already had notes in it.'],
['wynn','age','The arm keeps pointing at doors before anyone knocks.'],['wynn','age','The pact was renewed. I do not remember signing. I remember the pen.'],['wynn','age1','Same hall. Same bell. Same feeling that something is reading over my shoulder.'],['wynn','age','*the arm writes "AGAIN" on the table, then rubs it out*'],['wynn','age3','Each age, the arm gets a little fonder of me. That is the worrying part.'],
['phideus','age','Forty-one losses. Then a win. And now the count has started over, and I am oddly at peace with it.'],['phideus','age','Lesson one. Again. It is the most important lesson, so it is the one that comes back.'],['phideus','age','*rubs his bald head. Feels like he has done this exact thing, at this exact table.*'],['phideus','age1','I have taught this class before. Every face is new and I know all their mistakes.'],['phideus','age3','Third time around. I am getting the hang of losing slowly and winning once.'],
['','age','Has anyone else seen that hallway before? In a dream?'],['','age','*stops halfway through a sentence, sure they have said it before*'],['','age','The old banner looks good on the new wall.'],['','age1','Strange. I knew the guildmaster\'s name before anybody told me.'],['','age','I keep reaching for a sword that is not mine.'],['','age','The bards are already singing about the last age. They got it wrong.'],
['belger','vet','I came back stronger. I do not know where the strength was kept.'],['coyeen','vet','Same face, better tricks. I will take it.'],['vinarius','vet','The bear came back with me. The bear always comes back.'],['mechy','vet','My hands remember work my head forgot.'],['wynn','vet','I came back with my weapon. The arm came back with opinions.'],['phideus','vet','Forty-One came back with me. Of course it did.'],
['','heir','My father talked about this hall. He never told me it would feel like home.'],['','heir','*holds the family weapon like it is still warm*'],['','heir','They say I swing like my mother. I have only seen her swing in stories.'],
['','relic','The relic hums when nobody is looking. I looked.'],['','relic','We kept something from the last age. It keeps us, a little.'],
['','iron','Everything is heavier this age. Even the soup.'],['','storm','The sky has been arguing with itself all week.'],['','ash','The ash gets into everything. Even the dreams.'],['','grave','The graveyard is very quiet. Too quiet. Polite, almost.'],['','crown','Every boss I see, I picture a crown on it. Then I picture taking it.'],
['belger','','I polished my shield. Then the table. Then I could not stop.'],['belger','','If anyone needs guarding, I am free until supper.'],['belger','','I apologized to the door. I was holding it too firmly.'],['belger','','*practices looking stern in a spoon*'],['belger','','Somebody should check on the horses. I will check on the horses.'],['belger','','I stood in front of a falling bookcase today. The books are fine.'],['belger','','The fire is warm. The door is watched. All is well.'],
['coyeen','','I did not take the silver spoon. It followed me.'],['coyeen','','*counts the gold. Counts it again. Whistles.*'],['coyeen','','Whoever locked the pantry: thank you for the puzzle.'],['coyeen','','I have a system. The system is luck.'],['coyeen','','If the guard captain asks, I was here all night. If he asks what night, all of them.'],['coyeen','','*rolls a six. Rolls a six. Puts the dice away before anyone asks.*'],['coyeen','','I have feet on this table because the table and I have an understanding.'],
['vinarius','','The floorboards remember being trees. They like you.'],['vinarius','','*feeds a crumb to something in his beard*'],['vinarius','','I planted a seed in the corner. Nobody sit there for forty years.'],['vinarius','','The bear wants to know who finished the honey.'],['vinarius','','I was asleep. The bear was listening.'],['vinarius','','This salad and I grew up together.'],['vinarius','','Hm. Rain by evening. My knee told me. My other knee disagrees.'],
['mechy','','I fixed the clock. It is fast now. Very fast.'],['mechy','','Do not touch the blue arrow. Do not look at the blue arrow. Where is the blue arrow?'],['mechy','','I shot an apple off a tree. Then the tree off a hill.'],['mechy','','*one arrow is still going around the rafters*'],['mechy','','I do not miss. I take the scenic route.'],['mechy','','The goggles are staying on. This is about trust.'],['mechy','','If a small glowing circle appears under your chair: step left.'],
['wynn','','It likes the fire. I have stopped asking why.'],['wynn','','*the arm waves at the cook. Wynn apologizes to the cook.*'],['wynn','','It has started finishing my drinks. I do not know where they go.'],['wynn','','I read the small print on the soup. You cannot be too careful.'],['wynn','','Nobody arm wrestle me. I mean it. It has been practicing.'],['wynn','','*gently takes a fork away from his own hand*'],['wynn','','The cloak is red so you cannot see what got on it.'],
['phideus','','*polishes the sword. Polishes the shield. Polishes the head.*'],['phideus','','Lesson one: feet. Lesson two: feet. Lesson three: why are you looking at my feet?'],['phideus','','The hair retired. The chin still works.'],['phideus','','I have seen better stances on a broken chair. That chair there.'],['phideus','','*combs the goatee with a very small comb*'],['phideus','','Somebody asked if I get cold up here. Yes. Always. Next question.'],['phideus','','The knee says rain. The knee has never lost a bet.'],['phideus','','A draft! Somebody shut that door! I feel it before any of you!'],
['','inj','Ribs still hurt. I will be fine. Do not make me laugh.'],['','inj','It only hurts when I breathe, move, or exist.'],['','inj','The healer said rest. I am resting at this mug.'],['','inj','I have been bandaged by someone who was clearly wrapping a gift.'],
['','tired','I could sleep standing up.'],['','tired','*is asleep with both eyes open*'],['','tired','If I close my eyes it is only to think. Loudly. Through my nose.'],['','tired','I put my boots on the wrong feet. Then somebody else\'s feet.'],
['','low','I have been happier.'],['','low','I am fine. I am FINE. Pass the bread. ALL the bread.'],['','low','Nobody remembered it was my birthday. It was not, but still.'],
['','high','I could fight a dragon. A small one. Asleep.'],['','high','*hums, badly, with enormous confidence*'],['','high','Best guild in the city! And I have been thrown out of most of them.'],
['','won','Did you SEE that last one? I told it to sit, and it sat. On the healer, but still.'],['','won','We won! I have no idea how! Nobody ask!'],
['','lost','We do not talk about the last gate.'],['','lost','Next time, we go in through the door. Like adults.'],
['','dead','*raises a mug to an empty chair*'],['','dead','They still owed me three gold. I hope they keep it.'],
['','poor','Is the soup thinner, or am I seeing the bottom of the bowl more clearly?'],['','poor','I offered to pay in firewood. The innkeeper offered me the door.'],
['','rich','We have gold! Can we get a second spoon?'],['','rich','I slept on the treasure pile. Terrible for the back. Worth it.'],
['','pet','The companion ate my sock. It looked me in the eye while it did it.'],['','pet','Who has been teaching the companion to beg? It is better at it than I am.'],
['','late','The season is nearly over. I have achieved a great deal of sitting.'],['','first','New season. Same boots.'],
['!sk','','It goes straight through me. Look.'],['!sk','','I can feel it in my bones. Only there.'],['!sk','','I have not slept in weeks. It is wonderful.'],['!sk','','Nobody told me the chairs were cold.'],['!sk','','*looks for a finger under the table*'],['!sk','','I tried to whistle. A moth came out.'],['!sk','','On the bright side, no more haircuts.'],
['!ret','','Being dead was quiet. I do not recommend the food.'],['!ret','','I keep being thanked for coming.'],
['@wizard','','I turned the innkeeper into a newt. He got better. We do not discuss it.'],['@bard','','I am writing a ballad. You all die in verse three. Artistically.'],['@barbarian','','*bites the mug to see if it is real silver. It is now two mugs.*'],['@monk','','I have been meditating on this sausage for an hour.'],['@knight','','My armor squeaks. I am being hunted by a mouse in love.'],['@cleric','','I forgive you. You know what for.'],['@sorcerer','','I sneezed and the curtains changed color. You are welcome.'],['@artificer','','Has anyone seen a small brass thing? It is fast. It is angry.'],['@warden','','I sat down and a tree grew. I cannot get up now. It would be rude.'],['@druid','','I told the mice there was a spare room. There are forty of them.'],['@ranger','','I have tracked this smell for three days. It was me.'],['@rogue','','I picked my own pocket to stay sharp. I am good.'],['@warlock','','If I speak in another voice tonight, just nod.'],['@paladin','','I swore an oath not to swear. It is going d... delightfully.'],
['~orc','','In my tribe, we say grace by not eating the cook.'],['~halfling','','I am standing on two books and a cushion. Nobody says a word.'],['~cat','','*stares at an empty corner. Will not explain.*'],['~giant','','I hit my head on the sky again.'],['~gnome','','Who put the mugs on the TOP shelf? WHO?'],['~drake','','I warmed the soup. I also warmed the pot, the stove and the wall.'],['~wrt','','I was told to blend in. Ha. Ha. Ha. Beverage.'],['~dwarf','','My beard has been in this family for generations.'],['~elf','','I remember when this inn was a tree. It was a better inn.'],['~ember','','*lights the candle with one finger* What? It is faster.'],
];
/* the whole table */
const BG=[
{k:'toast',t:['To absent friends!','To absent enemies!','To the soup!','To whoever is paying!','To not dying on a weekday!','To the guildmaster! May they never find out!','To Gerald the moss!','To the door we came in by!']},
{k:'laugh',t:['...and THEN I realized it was not a horse!','...so I said, "That is no barrel, that is my aunt!"','...and that is why we are not allowed in the bathhouse.','...and the dragon said, "I only wanted directions!"','...so we gave the ogre the bill!','...and it was INSIDE the sandwich.']},
{k:'sleep',t:['Zzz...','Zzz... five more gates...','Zzz... no, you have the spiders...','Zzz... it is not stealing if...']},
{k:'hush',t:['*a fork falls. Everyone looks at the pantry.*','*something upstairs takes one step. Then no more steps.*','*the fire goes green for a moment. Nobody brings it up.*','*all the candles lean the same way*']},
];
/* after a meal, or after the bandages */
const BK={
stew:['There was a boot in it. I ate around the boot.','Is it meant to be chewy? It is delicious. Is it meant to be chewy?','*licks the bowl. Licks the spoon. Looks at your bowl.*','It tastes like my childhood. We were very poor.','I can feel my legs again. Both! I checked!','What IS it? No. Do not tell me. More.','*the soup is gone before the bowl lands*'],
coffee:['I can hear COLORS.','I have cleaned the armory. Twice. What is next?','My eyes do not close any more. Is that all right?','*vibrates gently*','I FEEL FINE. I FEEL VERY FINE. WHY IS EVERYONE SO SLOW?','This is not coffee. This is a threat.','Sleep is for people who have not met this mug.'],
cake:['Is it my birthday? It is NOW.','*eats the whole cake while looking you straight in the eye*','I take back what I said about this guild.','I would die for this cake. Put that in the contract.','There is honey in my glove. Worth it.'],
salve:['It smells like a wet goat. It WORKS like a wet goat too.','It tingles. Is it meant to tingle? It is tingling in a rhythm.','I ate a bit. Nobody told me not to.','Cold! COLD! Oh. Oh, that is nice.'],
surgeon:['They gave me a stick to bite. I bit the surgeon.','Thirty stitches! They spelled my name!','Good as new. Well. Good as last year.','*waves the arm around* Look! It goes BOTH ways again!','The surgeon said "oops" only once.'],
belger:['Thank the cook for me. And the goat.','I will eat this standing. In case.'],coyeen:['I already had two. Put this one on Belger\'s bill.','You PAID for this? I know where they keep them.'],vinarius:['I knew some of these carrots.','The bear says thank you. The bear also says: salmon.'],mechy:['Needs more lightning.','*shoots a crumb off the far wall, satisfied*'],wynn:['I got the first half. The arm got the rest.','*the arm is holding its own spoon*'],phideus:['Good. Elbow in when you stir, next time.','*there is soup in the goatee. Nobody is brave enough to say so.*'],
sk:['*it lands on the floor, under the chair* Lovely. Compliments to the cook.','I cannot taste it. I can hear it, though.'],
};
/* shouted in a fight */
const BF={
taunt:['Hey! Over here! Yes, you!','Pick on someone your own size!','Leave them alone. Try me.','Eyes on me, ugly!'],oheal:['Hold still.','That will scar nicely.','Patch job. Do not pick at it.'],
flask:['Tastes like a candle!','Who BREWED this? Again!','I can feel my face! Is this my face?'],fury:['WHY AM I SO ANGRY? I LOVE IT!','Everything is RED and I am HAPPY!','HOLD MY OTHER MUG!'],skin:['I am a WALL! Hit me! Go on!','I cannot bend my knees!','Knock knock! That is my forehead!'],feather:['I was having such a nice nap!','I saw my uncle! He says duck!','*coughs up a feather*'],
kill:['Next!','That one was mine!','Put it on the list!','And stay down!','Sorry! Not sorry!','Did everyone see that? EVERYONE?','Was that its leg or ours?','One less for supper!'],
big:['That was the BIG one!','I would like to sit down now!','Somebody draw this!','Tell the bard I was taller!'],
hurt:['Ow! That was my good side!','I felt that tomorrow!','Is this supposed to bend?','I have had worse soup!','Healer? Friend? Anyone?','Rude!'],
low:['I can see my ancestors. They look disappointed.','This is fine! This is FINE!','Tell my boots I loved them!','I am not dying! I am just leaning!'],
boss:['Oh good. A large one.','Why are they never SMALL?','I vote we come back tomorrow.','It looked smaller on the poster.','Does it have to look at ME?','Who wants to go first? Not it!'],
clear:['Is everyone still the same number of people?','Check the barrels! There is always a barrel!','Nobody touch anything. Coins do not count.','That went better than the rehearsal.','We HAD a rehearsal?'],
heal:['Less bleeding, please!','Walk it off! With my help!','Hold still! HOLD STILL!','This is coming out of your share!'],
belger:{kill:['Forgive me! And also, no!','Rest now. Over there.'],ult:['Friends! Behind me!'],hurt:['The shield is called Margaret! Apologize to her!'],oath:['Not on my watch!','You will have to go through Margaret!','Excuse me! That was meant for ME!']},
coyeen:{kill:['I had money on that!','Dropped this! It is mine now!'],ult:['Here! No, here! No, HERE!'],hurt:['Not the hair!'],d6:['SIX! Did you see? SIX!','The dice LOVE me!'],d1:['That does not count!','The floor is crooked!','I meant to do that!']},
vinarius:{kill:['Back to the soil with you.','You will make a lovely fern.'],ult:['Hold my staff. And my robe. And RUN.'],hurt:['I am an old man! And a large bear!'],roots:['Mind the gap!','They have been waiting all week for this.']},
mechy:{kill:['Straight through the middle! Both middles!','Did you like the swirl?'],ult:['EVERYTHING! AT ONCE!'],hurt:['My goggles! They are FINE! Carry on!'],ban:['Back in four seconds! Nobody move!','Goodbye! Hello soon!'],curve:['It knows what it did wrong.']},
phideus:{kill:['Forty-two! No. We do not count that one.','Class dismissed!','And THAT is why we keep the guard up!'],ult:['Everybody watch! I am only showing this ONCE!','Right! The WHOLE lesson!'],hurt:['Not the goatee!','Good hit! Terrible follow-through!'],rip:['Mine, thank you!','Predictable!','Too slow! And I have ONE KNEE!'],l0:['Feet!','What did I SAY about feet!'],l1:['Form a circle! Good! Goodbye!'],l2:['You were not using that!','Give me that!']},
wynn:{kill:['It is not me doing that! Mostly!','Clause nine: everybody loses.'],ult:['Fine. FINE. Off the leash.'],hurt:['It is enjoying this more than I am.'],cut:['No magic at the table!','Returned to sender!','I do not accept deliveries!']},
sk:{kill:['Welcome to the club!','It gets easier!'],hurt:['Joke is on you! Nothing in there!','That was load bearing!'],low:['I have died twice. I am getting GOOD at it.']},
};
/* said in the dark, between rooms */
const BM={
any:[['Left or right?','Which one smells less?','Neither.'],['Who is holding the map?','I thought the map was holding US.'],['Did that statue move?','*the statue is closer*'],['I need to stop.','For a rest?','For a moment of regret.'],['Is anyone else walking in step with something behind us?','Stop walking.','...It stopped.'],['Somebody packed only cheese.','You are welcome.'],['There was a sign back there.','What did it say?','"Turn back."','What did you do?','Turned it around.'],['What is that sound?','My knees.','BOTH of them?'],['I have scratched a mark on the wall so we do not get lost.','That is the fourth one.','I have scratched it every time we got here.'],['Do you smell burning?','That is the torch.','Do you smell OTHER burning?'],['After this I want a quiet life.','You said that in the last dungeon.','I said it QUIETER.'],['We should split up.','Who said that?','*nobody said that*']],
warren:[['It smells like wet goblin.','What does a dry goblin smell like?','Nobody has ever found out.'],['They stacked our old boots into a throne.','Are those MINE?']],
crypt:[['Do not read the names out loud.','Why?','Somebody might answer.'],['Such nice handwriting on these tombs.','"Here lies". It really commits.']],
webwood:[['Something just touched my neck.','That was me.','You are over THERE.'],['I like trees.','These do not like you back.']],
frost:[['I cannot feel my face.','I can. It is very cold.'],['Do not lick the wall.','*too late*','Mmph.']],
cinder:[['At least it is warm.','My boots are soup.'],['Who wears a cloak to a volcano?','Who wears YOUR face to a volcano?']],
vault:[['All this gold and nobody home.','That is what worries me.','That is what EXCITES me.'],['Is that chest breathing?','Everything breathes if you believe in it.']],
hollow:[['It is too quiet.','Somebody say something.','...','Not that.'],['The shadow is doing what I do. Late.']],
grotto:[['My socks have a tide.'],['A crab looked at me.','How?','Sideways.']],
tomb:[['"Cursed be all who enter."','Does it say anything about leaving?','It stops rather suddenly.'],['There is sand in everything.','Everything?','EVERYTHING.']],
manor:[['Somebody set the table for us.','That is nice.','With our names.'],['I do not trust a house with this many curtains.']],
spire:[['Do not look down.','I looked down.','And?','There is no down.'],['My hair is standing up.','It is an improvement.']],
foundry:[['What do they MAKE here?','Noise.'],['That machine winked at me.','Wink back. Do not be rude.']],
};
/* ---------- what really happened ----------
   [when, who speaks, who answers, lines]. speaker marks: 'in' was there, 'out' stayed home, 'mvp' did the most, 'dn' went down, '' anyone.
   {gate} {boss} {foe} {foes} {a_foe} {mvp} {dn} {dead} {n} are filled in from the guild's own memory */
const BR=[
['win','in','out',['We took {gate}.','Was it bad?','There was a moment with {a_foe}.','What kind of moment?','Long.']],
['win','in','in',['{gate}. Not our worst.','You were upside down for most of it.','I said not our WORST.']],
['win','in','in',['We should put up a plaque at {gate}.','Saying what?','"Mind the step." I fell on that step.']],
['win','out','in',['So how was {gate}?','Dark. Loud. Full of {foes}.','And the inside?']],
['win','in','',['{n} fights in {gate} and I only screamed twice.','I heard nine.','Two long ones, then.']],
['win','in','in',['Do you think they will miss us at {gate}?','We killed everybody at {gate}.','So... no?']],
['boss','in','in',['{boss} looked taller on the poster.','{boss} looked taller BEFORE we hit its knees.']],
['boss','in','out',['We beat {boss}.','What did it say at the end?','"Ow", mainly.']],
['boss','in','in',['I keep thinking about {boss}.','Nightmares?','No, the hat. It would suit me.']],
['boss','in','in',['Who landed the last hit on {boss}?','Me.','I also thought it was me.','*both reach for the last bread roll*']],
['boss','','in',['The market is selling little wooden figures of {boss}.','How do they look?','Better than you did.']],
['boss','in','',['{boss} had a name plate on the door.','And?','I kept it.','You took {boss}\'s DOOR?']],
['foe','in','in',['I have {foe} in my hair.','Which part of it?','I was hoping you would not ask.']],
['foe','in','out',['Guess how many {foes}.','Ten?','More.','...Are you going to tell me?','No. I want you to lie awake.']],
['foe','in','in',['One of those {foes} looked at me like it knew me.','Did it?','We went to school together. It is a small town.']],
['foe','in','in',['Do {foes} have feelings?','They had a lot of them at the end there.']],
['foe','in','',['I can do {a_foe} impression.','Please do not.','*does {a_foe} impression*','The dog has left the building.']],
['foe','out','in',['What do {foes} smell like?','Come closer.','Oh. OH.']],
['mvp','mvp','in',['I do not want to make a fuss about {gate}.','You had a sash made.','It was on SALE.']],
['mvp','in','mvp',['You carried us in {gate}.','It was a team effort.','No, you literally carried me. Thank you.']],
['mvp','out','mvp',['They say you won {gate} on your own.','Who says?','You. At breakfast. And lunch.']],
['mvp','mvp','',['Did I mention {gate}?','You have mentioned {gate}.','Then you will remember the part where I was brilliant.']],
['mvp','in','in',['{mvp} was something else in {gate}.','Do NOT say that where {mvp} can hear it.','*{mvp} heard it*']],
['dn','dn','in',['Thank you for getting me up in {gate}.','You were lying on my sandwich.']],
['dn','in','dn',['You went down in {gate}.','I was resting.','Your eyes were open.','I was resting ALERTLY.']],
['dn','dn','out',['I saw a bright light in {gate}.','The great beyond?','A torch. Somebody had dropped it on me.']],
['dn','in','dn',['How is the head?','Which one of you is asking?']],
['dn','out','dn',['I hear you hit the floor in {gate}.','The floor started it.']],
['lost','in','in',['So. {gate}.','We said we would not say it.','You said "{gate}" in your sleep.']],
['lost','in','out',['{gate} did not go to plan.','What was the plan?','Winning.']],
['lost','in','in',['We will go back to {gate}.','And do what differently?','Not lose.','*writes it down*']],
['lost','out','in',['You are back early from {gate}.','It was an early sort of place.']],
['lostboss','in','in',['{boss} is still down there.','Probably telling its friends about us.','Do you think it is doing my voice?']],
['fled','in','in',['We did not run from {gate}.','We left with purpose.','At speed.','With PURPOSE.']],
];
const BRS=[
['win','in','I can still hear {gate}. It sounds like dripping.'],['win','out','*pretends not to care that nobody took them to {gate}*'],['win','out','Next time, {gate}, and I am coming. I packed yesterday.'],['win','in','I have a blister from {gate}. I have named it {boss}.'],['boss','in','*acts out the death of {boss}, with a spoon as {boss}*'],['boss','in','If anybody asks, {boss} was twice that size.'],['foe','in','*picks a piece of {foe} off a sleeve and looks for somewhere to put it*'],['foe','in','I have had it up to HERE with {foes}. {a_foe} was standing on my foot at the time.'],['mvp','mvp','*has brought a chair that is slightly taller than the others*'],['dn','dn','I was not unconscious in {gate}. I was listening to the floor.'],['lost','in','*draws a map of {gate} in spilled ale, crosses out the part with the mistake*'],['lost','in','{gate} was a learning experience. I learned I hate {gate}.'],
];
/* for the ones who did not come back */
const BDD=[
['',['I set a place for {dead} again.','Leave it.','I was going to.']],
['',['{dead} still owes me money.','You would give it all back to be asked again.','Twice over.']],
['',['What was the last thing {dead} said to you?','"Budge up."','*moves over a little on the bench*']],
['',['I keep hearing {dead} on the stairs.','It is a loose board.','I know. Do not fix it.']],
['',['{dead} would have hated this soup.','{dead} hated every soup.','Never left any, though.']],
['',['Did {dead} have family?','*looks around the table*','Right. Yes.']],
['',['I went through {gate} again in my head.','You could not have done anything.','I know. I just go back to walk with them.']],
['',['They want to know what to carve for {dead}.','Something true.','"Always late, never missing."']],
['',['{dead} taught me that knot.','It is a terrible knot.','It is. I will never tie another.']],
['',['I laughed at something today.','Good.','Then I turned to tell {dead}.']],
['',['Somebody took {dead}\'s mug off the hook.','I washed it. It is back.','*nods for a while*']],
['',['How long do we leave the candle for {dead}?','Until somebody says to stop.','Then nobody say it.']],
['',['{dead} once ate eleven eggs for a bet.','It was twelve.','It was eleven. {dead} told everyone twelve.','Then it was twelve.']],
['old',['Been a while since anyone said {dead}\'s name.','Then say it again.','{dead}.','*taps a mug on the table, once*']],
['old',['The new ones never met {dead}.','Then tell them.','Where would I even start?','The goat.','...The goat.']],
['belger',['Nobody is watching the door.','Belger always watched the door.','*moves a chair to face the door*']],
['belger',['I dropped a cup and waited for somebody to catch it.','He would have.']],
['coyeen',['My purse is still here.','I know. It is awful.','I left it out all night. I left it OPEN.']],
['coyeen',['I found his dice.','Are they loaded?','I have not rolled them. I do not want to know.']],
['vinarius',['Something is growing where he used to sit.','Do not move it.','I watered it.']],
['vinarius',['The bees came to the window today.','Did you tell them?','They already knew.']],
['mechy',['There is an arrow still going around the rafters.','Leave it.','It stops for a moment, over his chair.']],
['phideus',['Somebody dropped their elbow at practice today.','Did you fix it?','I heard him say it. So yes.']],
['phideus',['There is a forty-second mark on his shield.','Who put it there?','We all did.']],
['wynn',['The fire burned red tonight.','It does that now.','He would say not to read too much into it. Then he would read all of it.']],
];
const BDS=['*turns {dead}\'s mug the right way up, then upside down again*','*pours two. Drinks one.*','I keep saving up things to tell {dead}.','{dead} had the bunk by the window. I told the new one it was broken.','I am not sad. It is the onions. I am not near any onions.','*hums the tune {dead} used to get wrong, and gets it wrong on purpose*','{dead} laughed like a door. I would give a lot for that door.','*has carved a small {dead} out of bread. Cannot bring themselves to eat it.*'];
/* between rooms, about this very dungeon */
const BMK=[
['That was {n} {foes}.','You counted?','I was not busy. I was behind you.'],['If I see one more {foe}...','*you see one more {foe}*'],['I am going to write to somebody about all these {foes}.'],['Do you think the {foes} have a word for us?','I think they have several.'],['I am starting to tell the {foes} apart.','Do not name them.','Too late. That was Susan.'],['{n} {foes} and not ONE of them said sorry.'],
];
const plur=w=>/(s|x|ch|sh)$/.test(w)?w+'es':/[^aeiou]y$/.test(w)?w.slice(0,-1)+'ies':/(wolf|thief|elf)$/.test(w)?w.slice(0,-1)+'ves':/man$/.test(w)?w.slice(0,-2)+'en':w+'s',anA=w=>(/^[aeiou]/i.test(w)?'an ':'a ')+w;
function bFill(t,m,i=0){let sb=i>0;const f=(m.foe||'goblin').toLowerCase(),b=m.boss||'the big one',first=s=>String(s||'').split(' ')[0];const o=t.replace(/\{(\w+)\}/g,(_,k)=>k==='gate'?m.n:k==='boss'?(sb?/^The /.test(b)?b:b.split(/ the |[ ,]/)[0]:(sb=true,b)):k==='foe'?f:k==='foes'?plur(f):k==='a_foe'?anA(f):k==='n'?m.k||m.rooms||5:k==='mvp'?first(m.mvp):k==='dn'?first(m.dnn):k==='dead'?first(m.dead):'');return o.replace(/(^|[.!?] |^\*)([a-z])/g,(x,a,c)=>a==='*'?x:a+c.toUpperCase())}
const bAgo=m=>(G.sea-m.sea)*WEEKS+G.wk-m.wk;
/* does this memory fit, and who at the table can tell it */
function bMem(H,solo){const L=[];for(const m of (G.mem||[]).slice(0,5)){const ago=bAgo(m);if(ago>4)continue;const K={win:m.win,boss:m.win&&m.boss,foe:m.foe&&!m.fled,mvp:m.win&&m.mvp&&m.id.length>1,dn:m.dn.length>0,lost:!m.win&&!m.fled,lostboss:!m.win&&m.boss&&!m.fled,fled:m.fled},is=(q,h)=>!q||(q==='in'?m.id.includes(h.i):q==='out'?!m.id.includes(h.i):q==='mvp'?h.i===m.mid:q==='dn'?m.dn.includes(h.i):0),w=ago<1?3:ago<2?2:1;
 if(solo){for(const x of BRS)if(K[x[0]]){const P=H.filter(h=>is(x[1],h));if(P.length)L.push([{x,m,P},w])}}
 else for(const x of BR)if(K[x[0]]&&!(m.d.length&&x[0]!=='lost')){const P=[];for(const a of H)if(is(x[1],a))for(const b of H)if(a!==b&&is(x[2],b)&&!(x[0]==='mvp'&&/\{mvp\}/.test(x[3].join(''))&&(a.i===m.mid||b.i===m.mid)&&x[1]==='in'&&x[2]==='in'))P.push([a,b]);if(P.length)L.push([{x,m,P},w])}}
 const c=tkPick(L,c=>(solo?c.x[2]:c.x[3][0]+c.x[3][1])+c.m.n);if(!c)return null;const p=c.P[Math.random()*c.P.length|0];if(solo)return{a:p,b:null,L:[bFill(c.x[2],c.m)]};return{a:p[0],b:p[1],L:c.x[3].map((t,i)=>bFill(t,c.m,i&&/\{boss\}/.test(c.x[3].slice(0,i).join(''))?1:0))}}
/* the fallen: lately lost first, and now and then someone from long ago */
const bGrief=()=>{const d=G.dead.find(d=>bAgo(d)<=5&&!G.ros.some(h=>h.n===d.n));return d?{d,ago:bAgo(d)}:null};
function bMourn(H,old){const g=bGrief(),d=old?G.dead.filter(d=>bAgo(d)>5)[Math.random()*Math.min(12,G.dead.length)|0]:g&&g.d;if(!d||!H.length)return null;const nk=Object.keys(LOOK).find(k=>LOOK[k]===unsk(d.sp)&&NAMED[k].n===d.n),m={n:d.at,dead:d.n};
 if(H.length<2||!old&&Math.random()<.3){const t=tkPick(BDS.map(x=>[x,1]),x=>x+d.n);return{a:H[Math.random()*H.length|0],b:null,L:[bFill(t,m)]}}
 const x=tkPick(BDD.filter(x=>x[0]===''||x[0]==='old'&&old||x[0]===nk).map(x=>[x,x[0]===nk?4:x[0]==='old'?3:1]),x=>x[1][0]+d.n);const[a,b]=shuf(H);return{a,b,L:x[1].map(t=>bFill(t,m))}}
/* ---------- who speaks next ----------
   every line remembers when it was last heard. fresh ones first, then whatever has been quiet the longest */
const TK={n:0,m:{}};try{Object.assign(TK,JSON.parse(localStorage.getItem('raid_dynasty_tk')||'{}'))}catch(e){}
const tkId=s=>{let h=5381;for(let i=0;i<s.length;i++)h=(h*33^s.charCodeAt(i))>>>0;return h.toString(36)};
function tkPick(L,txt){if(!L.length)return null;const R=L.map(([x,w])=>{const k=tkId(txt(x));return{x,w,k,t:TK.m[k]||0}}),fresh=R.filter(r=>!r.t);let P=fresh.length?fresh:R.sort((a,b)=>a.t-b.t).slice(0,Math.max(1,Math.ceil(R.length*.3))),s=Math.random()*P.reduce((a,r)=>a+r.w,0),c=P[0];for(const r of P)if((s-=r.w)<=0){c=r;break}TK.m[c.k]=++TK.n;clearTimeout(TK.sv);TK.sv=setTimeout(()=>{try{localStorage.setItem('raid_dynasty_tk',JSON.stringify({n:TK.n,m:TK.m}))}catch(e){}},800);return c.x}
const bIs=(q,h)=>!q||(q==='!sk'?!!h.sk:q==='!ret'?!h.sk&&(h.rz===1||h.tr==='returned'):q[0]==='@'?h.c===q.slice(1):q[0]==='~'?!h.sk&&h.sp===q.slice(1):q[0]==='#'?h.tr===q.slice(1):h.nk===q);
const bVet=h=>(h.hist||[]).some(x=>/veteran of the last/.test(x));
const bWhen={age:()=>ageN()>0,age1:()=>ageN()>0&&G.sea===1,age3:()=>ageN()>=2,vet:h=>ageN()>0&&bVet(h),heir:h=>ageN()>0&&(h.hist||[]).some(x=>/^Heir of /.test(x)),iron:()=>law('iron'),storm:()=>law('storm'),ash:()=>law('ash'),grave:()=>law('grave'),crown:()=>law('crown'),relic:()=>(G.arel||[]).length>0,inj:h=>h.inj>0,tired:h=>h.en<40&&!h.sk,low:h=>h.mo<35,high:h=>h.mo>78,won:()=>G.lr===1,lost:()=>G.lr>1,dead:()=>G.dead.length&&G.dead[0].sea===G.sea&&G.wk-G.dead[0].wk<3,poor:()=>G.gold<150,rich:()=>G.gold>5000,pet:()=>petL().length>0,late:()=>G.wk>=WEEKS-1,first:()=>G.wk===1};
const BAGE=/^(age|age1|age3|vet|heir|iron|storm|ash|grave|crown|relic)$/;
const bSolo=h=>tkPick(BS.filter(([q,w])=>bIs(q,h)&&(!w||bWhen[w](h))).map(x=>[x,BAGE.test(x[1]||'')?(G.sea===1?5:2.4)*(x[0]?1.3:1):x[0]?x[0][0]==='@'||x[0][0]==='~'?1.5:2.2:x[1]==='inj'||x[1]==='dead'?3:1.6]),x=>x[2]);
/* two heroes out of a crowd, and what they have to say to each other */
function bDuo(H){const L=[];for(const d of BD){const pw=d[3]==='vet'||d[3]==='heir';if(d[3]&&!pw&&!bWhen[d[3]](H[0]))continue;const A=H.filter(h=>bIs(d[0],h)),P=[];for(const a of A)for(const b of H)if(a!==b&&bIs(d[1],b)&&(!pw||bWhen[d[3]](b)))P.push([a,b]);if(P.length)L.push([{d,P},(d[0]&&d[1]?3.2:d[0]||d[1]?1.7:1)*(d[3]?G.sea===1?2.6:1.4:1)])}const x=tkPick(L,x=>x.d[2][0]+x.d[2][1]);if(!x)return null;const[a,b]=x.P[Math.random()*x.P.length|0];return{a,b,L:x.d[2]}}
const bFed=(h,k)=>tkPick([...(h.sk?BK.sk.map(x=>[x,4]):[]),...(BK[h.nk]&&KIT[k][3]==='f'?BK[h.nk].map(x=>[x,2.5]):[]),...BK[k].map(x=>[x,1])],x=>x+k);
const bAct=t=>/^\*[^*]*\*$/.test(t),bTxt=t=>bAct(t)?t.slice(1,-1):t.replace(/\*([^*]+)\*/g,'($1)'),bLen=t=>Math.max(2.1,Math.min(5.4,1.3+t.length*.052));
/* ---------- shouted over the noise ---------- */
function bark(u,k,p=1){if(!u||u.down||u.dead||!CF.ch||still||Math.random()>p)return;const now=performance.now();if(now<(ui.bkT||0))return;const h=gl(u.id);if(!h)return;const own=(BF[h.nk]||{})[k]||[],sk=h.sk?BF.sk[k]||[]:[],any=BF[k]||[],t=tkPick([...own.map(x=>[x,3]),...sk.map(x=>[x,3]),...any.map(x=>[x,1])],x=>x),e=t&&el(u.id);if(!e)return;ui.bkT=now+(own.length&&!['kill','hurt'].includes(k)?4200:6800);for(const q of document.querySelectorAll('.brk'))q.remove();const d=document.createElement('div');d.className='brk';d.textContent=bTxt(t);d.dataset.u=u.id;$('#bf').append(d);brkGo();setTimeout(()=>d.remove(),Math.max(1900,900+t.length*45))}
function brkGo(){const B=document.querySelectorAll('#bf>.brk');if(!B.length)return;const f=$('#bf').getBoundingClientRect();for(const d of B){const e=el(d.dataset.u),s=e&&(e.querySelector('.sprt')||e).getBoundingClientRect();if(!s||!s.width){d.remove();continue}const w=d.offsetWidth,h=d.offsetHeight,cx=s.left+s.width/2-f.left,x=cl(cx-w/2,6,f.width-w-6);d.style.left=x+'px';d.style.top=Math.max(6,s.top-f.top+s.height*.16-h-8)+'px';d.style.setProperty('--tx',cl(cx-x,14,w-14)+'px')}}
/* ---------- muttered between rooms ---------- */
function bRoom(r){const q=r.map[r.cur];if(q.bt===undefined){const H=r.u.filter(u=>!u.dead&&!u.down).map(u=>gl(u.id)).filter(Boolean);q.bt=0;if(CF.ch&&H.length&&Math.random()<.8){const own=H.length>1&&Math.random()<.4?bDuo(H):null;if(own&&!own.L.some(t=>/soup|table|mug|chair|fire|roof|supper|tea|bread|sausage|stew|pantry|pie|tavern/i.test(t)))q.bt=own.L.map((t,i)=>[(i%2?own.b:own.a).n.split(' ')[0],t]);else{const kt=Object.entries(r.kt||{}).sort((a,b)=>b[1]-a[1])[0],kk=kt&&kt[1]>2&&Math.random()<.45?tkPick(BMK.filter(x=>x.length===1||H.length>1).map(x=>[x,1]),x=>x[0]):null;if(kk){const[a,b]=shuf(H);q.bt=kk.map((t,i)=>[(i%2?b:a).n.split(' ')[0],bFill(t,{foe:kt[0],k:kt[1]})])}else{const t=tkPick([...BM.any.map(x=>[x,1]),...(BM[r.g.th]||[]).map(x=>[x,3])].filter(([x])=>x.length===1||H.length>1),x=>x[0]);if(t){const[a,b]=shuf(H);q.bt=t.map((s,i)=>[(i%2?b:a).n.split(' ')[0],s])}}}}}
 return q.bt?`<div class="mut2">${q.bt.map(([n,t])=>`<p>${bAct(t)?`<i>${/^(nobody|too late|the |you see |\.\.\.)/.test(bTxt(t))?'':`<b>${esc(n)}</b>`}${esc(bTxt(t))}</i>`:`<b>${esc(n)}</b>${esc(bTxt(t))}`}</p>`).join('')}</div>`:''}
