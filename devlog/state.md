## Channel Model
Currently, the channel is modeled as such:
    Line of sight (LOS): the energy diminishes by the direct distance between alice and bob, I don't know if my code currently checks if that path even exists.
    Alice trasnmits, hits one scattering point, goes to bob
    we use the length of that path to determine the path loss
    and we sum all paths together

    Only one bounce is currently counted, and a path that couldve bounced from a scatterer to another one and then finally to bob is not considered.