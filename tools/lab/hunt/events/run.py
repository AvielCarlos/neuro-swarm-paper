from sig import *
h.score('Short coins hot with weak-currency retail (share of spot volume in TRY and similar pairs)',heat(),'events')
h.score('Short coins that lost a spot pair unexpectedly',short_events(events('end'),(60,120),(100,200)),'events')
h.score('Short coins just given an extra spot pair',short_events(events('start'),(60,120),(100,200)),'events')
h.score('Short coins with a low unit price',unit(),'events')
