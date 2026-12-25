12/25
    Merry Christmas

    Jakes' Model essentially states that for a purely scattering environemnt, 
    if Eve is more than half a wavelength away from either bob or alice, 
    the channel that a Eve(eavesdropper) would experience would be completely decoreelated

    Today's goal, and the next chunk of this simulation will be playing around 
    with that fact

    And this is what I got as brief preliminary results

![Bob's CSI after small moves](../figures/bob_moves.png)

    Not too sure if it worked
    but it is interesting to note that for step 0.5 and 1.0 (half a wavelenth and a full wavelength away)
        the slope of the line is tends in a different direction than the lines of the steps less than half a wavelength

    additionally, I updated how the room was generated. 

12/22 CFR 
   Today I worked on plotting channel frequency response
    Plotted the magnitude reponse using CSI ampitude
    , and the phase reponse (CSI phase)
    The slope of the phase response plot gives the delay.

    I modeled the channel as a list of many paths (for multipath) that each have their own length L (after n many reflections around the room) and amplitudes.

    One thing I also learned during this process and the research is that if you slack the magnitude plot over the phase flot vs freq, it is the 
        same layout as a Bode plot for a filter. Where in my case today, the filter is the room.
        ![CSI amplitude and phase](../figures/csi.png)
12/20 (simulating the room)
    keeping today light, just simulating the room that alice and bob are in and a way to add a  number of 
    reflectors at random locations

    this is a 2d sim btw

    set up the physics constants of the sim such as speed of light and the carrier frequency I am working at

    the next time i work on this, lets work on the channel response function H(f) (channel as a function of frequency I beleive)