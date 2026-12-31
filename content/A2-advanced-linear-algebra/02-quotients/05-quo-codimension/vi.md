---
title: Gian phòng vô tận, ba ổ khóa
form: 2
quote: "Số kệ đã đếm: 41. Số kệ còn lại: vẫn như cũ. Đã cho người đi lấy thêm phấn."
by: "Oliver viết trên khung cửa kho, thứ sáu"
---

Cửa thì có tới ba ổ khóa, mà căn phòng sau cửa thì vẫn không có chỗ nào gọi là cuối.

Đó là gian kho của lò hơi, nơi cất mọi công thức đốt lửa. Mỗi công thức là một đa thức, nghĩa là tổng của các lũy thừa của $x$ có số đứng trước, và nó cho biết lúc $x$ giờ lửa phải cao chừng nào. Kệ đầu tiên để công thức $1$, kệ kế bên để $x$, rồi $x^2$, rồi $x^3$, cứ thế mãi không có kệ cuối cùng. Mọi công thức khác đều pha từ những công thức này. Vậy không gian $V$ gồm mọi công thức không có số chiều hữu hạn.

Lúc một giờ, hai giờ và ba giờ, bà Gessolk đốt lò uống trà, và khi ấy bà không muốn có chút lửa nào. Vì thế cửa kho có ba ổ khóa. Ổ thứ nhất chỉ quay khi công thức $p$ có $p(1)=0$, ổ thứ hai đòi $p(2)=0$, ổ thứ ba đòi $p(3)=0$. Những công thức qua được cả ba ổ làm thành một không gian con $W$ của $V$. Công thức $(x-1)(x-2)(x-3)$ qua được. Nhân nó với $x$, với $x^2$, và cứ thế, cũng qua được. Vậy $W$ cũng không có số chiều hữu hạn.

![Hình 1. Gian kho và cánh cửa. Dãy kệ kéo dài không có điểm cuối, còn cửa có ba ổ khóa.](figs/01-vi.svg)

Oliver muốn biết ba ổ khóa giữ lại bao nhiêu. Cậu cầm phấn đi đếm kệ. Vô tận trừ đi vô tận thì còn bao nhiêu?

## Một phép trừ có ba kết quả

Từ một cái kho vô tận, người ta có thể lấy đi một phần vô tận theo nhiều cách.

| Lấy đi | Còn lại |
|---|---|
| Tất cả các kệ | $0$ kệ |
| Mọi kệ từ $x^3$ trở đi | $3$ kệ: $1$, $x$, $x^2$ |
| Mọi kệ có số mũ chẵn: $1,x^2,x^4,\dots$ | vô số kệ: $x,x^3,x^5,\dots$ |

Hàng nào cũng là "vô tận trừ vô tận", mà kết quả lần lượt là $0$, $3$ và vô tận. Vậy phép trừ ấy không có nghĩa. Oliver bỏ viên phấn xuống ở kệ thứ 41.

Còn một cách khác. Hôm thứ ba ta đã lập không gian thương $V/W$: hai công thức được coi là một nếu hiệu của chúng thuộc $W$. Số chiều của nó cho biết còn thấy được bao nhiêu khi không nhìn $W$. Muốn biết điều đó, chẳng ai cần biết $V$ lớn chừng nào.

## Ba số đọc và ba chìa khóa

Hai công thức $p$ và $q$ hơn kém nhau một phần tử của $W$ khi và chỉ khi $p-q$ bằng $0$ tại $1$, tại $2$ và tại $3$. Nói cách khác, tại ba chỗ ấy chúng có giá trị giống nhau. Vậy ánh xạ cần xét là

$$T(p)=(p(1),\,p(2),\,p(3)).$$

Nó đưa một công thức tới ba số đọc, và hạt nhân của nó là $W$. Định lý hôm thứ tư nói rằng $V/W$ là một bản sao của ảnh của $T$. Những bộ ba nào đạt tới được? Đến đây thì ba chiếc chìa khóa rơi từ túi tạp dề của bà Gessolk trở nên hữu ích. Trên mỗi chìa có khắc một công thức, và chìa nào cũng kẹt ở đúng một ổ.

| Chìa | Công thức | Tại 1 | Tại 2 | Tại 3 |
|---|---|---:|---:|---:|
| Thứ nhất | $\tfrac12(x-2)(x-3)$ | 1 | 0 | 0 |
| Thứ hai | $-(x-1)(x-3)$ | 0 | 1 | 0 |
| Thứ ba | $\tfrac12(x-1)(x-2)$ | 0 | 0 | 1 |

![Hình 2. Ba chiếc chìa vẽ thành đường cong. Mỗi đường cao 1 tại một trong ba chỗ và cao 0 tại hai chỗ còn lại.](figs/02-vi.svg)

Có ba chìa này thì bộ ba $(a,b,c)$ nào cũng làm được: lấy $a$ lần chìa thứ nhất, $b$ lần chìa thứ hai, $c$ lần chìa thứ ba rồi cộng lại. Vậy ảnh là cả $\mathbb R^3$, và $V/W\cong\mathbb R^3$. Ba ổ khóa giữ lại ba chiều.

Con số này gọi là **đối chiều** của $W$ trong $V$:

$$\operatorname{codim}W=\dim V/W$$

Số chiều nói $W$ lớn chừng nào. Đối chiều nói $W$ còn thiếu bao nhiêu mới bằng cả $V$. Ở đây số thứ nhất không hữu hạn, còn số thứ hai là 3.

::: {.verse}
**Bốn mươi mốt**

| Đếm từ kệ một, kệ hai,
| Bốn mươi kệ nữa vẫn dài như xưa.
| Thôi thì đếm khóa cho vừa:
| Một, hai, ba ổ, trời chưa kịp chiều.
:::

## Giá của một ổ khóa

Với không gian có số chiều hữu hạn, từ mới này rất dễ hiểu, vì ở đó ta được phép trừ: $\operatorname{codim}W=\dim V-\dim W$. Trong $\mathbb R^3$, mặt phẳng qua $0$ có đối chiều $3-2=1$, đường thẳng có $3-1=2$, điểm $0$ có $3$. Cả không gian có đối chiều $0$, vì chẳng thiếu gì.

![Hình 3. Ba không gian con. Mũi tên cam là những hướng còn thiếu. Mặt phẳng thiếu một, đường thẳng thiếu hai, điểm 0 thiếu ba.](figs/03-vi.svg)

Mặt phẳng cho bằng một phương trình, đường thẳng bằng hai, điểm bằng ba. Có phải phương trình nào cũng lấy đi một chiều không? Oliver bây giờ mê khóa quá rồi, cậu lắp thêm ổ thứ tư. Ổ này đòi $p(1)+p(2)=0$. Nhưng ai đã qua hai ổ đầu thì có $p(1)=0$ và $p(2)=0$, nên ổ thứ tư tự quay. Nó không lấy đi gì. Giá mà cậu đòi $p(4)=0$ thì đã mất thêm một chiều: $(x-1)(x-2)(x-3)$ qua được các ổ cũ, mà tại $4$ có giá trị $3\cdot2\cdot1=6$.

Vậy đối chiều đếm các điều kiện **độc lập**, tức những điều kiện không suy ra được từ các điều kiện kia. Ba điều kiện độc lập gộp lại là một ánh xạ tuyến tính lên $\mathbb R^3$, như ta đã thấy. Chiều ngược lại cũng đúng. Cho $W$ có đối chiều $k$ trong một không gian trên trường $F$. Khi đó $V/W$ có một cơ sở gồm $k$ vector, và nhờ nó mỗi lớp kề thành một danh sách $k$ số. Thế là ánh xạ thương trở thành một ánh xạ từ $V$ lên $F^k$ với hạt nhân $W$. Mỗi số trong $k$ số ấy cho một phương trình "số này bằng $0$". Không gian con có đối chiều $k$ là phần còn lại sau $k$ phương trình tuyến tính độc lập, dù $V$ lớn đến đâu. Khi chỉ có một phương trình, tức đối chiều 1, không gian con ấy gọi là một **siêu phẳng**.

Ta cũng có thể đi qua từng ổ khóa một. Gọi $W_1$ là các công thức qua ổ thứ nhất, $W_2$ là các công thức qua hai ổ đầu, và $W_3=W$. Ổ thứ nhất đọc một số là $p(1)$, nên giữ lại một chiều của $V$. Ổ thứ hai đọc $p(2)$, và trên $W_1$ số ấy vẫn còn tùy ý, như các bội của chìa thứ hai cho thấy. Nó giữ lại một chiều của $W_1$. Cũng như vậy, ổ thứ ba giữ lại một chiều của $W_2$.

![Hình 4. Bốn không gian lồng vào nhau. Mỗi ổ khóa lấy đi một chiều, dù không gian nào cũng vô tận.](figs/04-vi.svg)

Tổng $1+1+1=3$ không phải tình cờ. Lấy một dãy lồng nhau bất kỳ $U\subseteq W\subseteq V$. Định lý hôm qua nói $(V/U)/(W/U)\cong V/W$. Vậy $\dim V/U$ bằng $\dim V/W$ cộng với $\dim W/U$. Đi theo một dãy lồng nhau thì các đối chiều cộng lại.

Bản thân đối chiều cũng có thể vô hạn. Các công thức chỉ có số mũ chẵn làm thành một không gian con, và một tổng pha từ các kệ $x,x^3,x^5,\dots$ chỉ thuộc về nó khi tổng ấy bằng $0$. Thành ra các kệ này có những lớp kề độc lập, nhiều vô hạn. Không số hữu hạn ổ khóa nào tả được không gian con ấy.

## Phần dư là một cái tên

Công thức $x^3$ cho ba số đọc $1,8,27$. Nhờ các chìa khóa ta tìm được một công thức ngắn hơn cho cùng ba số ấy. Một lần chìa thứ nhất, tám lần chìa thứ hai và 27 lần chìa thứ ba cộng lại là

$$6x^2-11x+6.$$

Tại $1$ nó bằng $6-11+6=1$, tại $2$ bằng $24-22+6=8$, tại $3$ bằng $54-33+6=27$. Ai chỉ đọc lúc một, hai và ba giờ thì không phân biệt được hai công thức này. Hiệu của chúng qua được mọi ổ khóa:

$$x^3-(6x^2-11x+6)=(x-1)(x-2)(x-3)$$

![Hình 5. Đường cong của x³ và đường cong của 6x² − 11x + 6. Chúng gặp nhau tại 1, 2 và 3. Từ 1 đến 3 chúng đi sát bên nhau, ra ngoài thì tách ra.](figs/05-vi.svg)

Ở trường bạn đã làm việc này với các con số. $17$ chia $5$ được $3$, dư $2$. Ở đây $x^3$ chia cho $m=(x-1)(x-2)(x-3)$ được $1$, dư $6x^2-11x+6$. Công thức $p$ nào cũng chia được cho $m$ như thế:

$$p=g\cdot m+r,\qquad r=a+bx+cx^2$$

Ta trừ dần các bội của $m$ cho đến khi không còn $x^3$ và các lũy thừa cao hơn. Phần $g\cdot m$ qua được mọi ổ khóa, nên $p$ và phần dư $r$ nằm trong cùng một lớp kề. Mà mỗi lớp kề chỉ có một $r$ như vậy. Thật thế, hiệu của hai phần dư sẽ bằng $0$ tại ba chỗ, trong khi một đường cong $a+bx+cx^2$ không đồng nhất bằng $0$ chỉ chạm sàn nhiều nhất hai lần. Vậy phần dư là một cái tên của lớp kề, và tên ấy gồm ba số $a,b,c$. Ta lại gặp số 3.

Bây giờ có thể bỏ các ổ khóa đi. Cho $F$ là một trường bất kỳ và $m$ là một đa thức bậc $d\ge1$ với các hệ số trong $F$. Ta hẹn nhau không nhìn các bội của $m$. Chúng làm thành một không gian con, viết là $(m)$. Phần dư có các lũy thừa $1,x,\dots,x^{d-1}$, tức là $d$ số. Trong lớp kề của nó không có phần dư nào khác: hiệu của hai phần dư sẽ là một bội của $m$ có bậc nhỏ hơn $d$, và chỉ có $0$ là như thế. Vậy

$$\operatorname{codim}(m)=\dim F[x]/(m)=d,$$

trong đó $F[x]$ là không gian mọi đa thức trên $F$.

## Một số có bình phương bằng âm một

Bỏ ổ khóa đi thì được lợi gì? Lấy $m=x^2+1$ trên các số thực. Nó không bằng $0$ ở đâu cả, nên chẳng có ổ khóa nào ứng với nó. Nhưng ta vẫn có thể hẹn nhau không nhìn các bội của nó. Khi ấy $x^2+1$ được coi là $0$, và $x^2$ với $-1$ có chung một bóng. Các phần dư có dạng $a+bx$.

| Công thức | Rút gọn thế nào | Phần dư |
|---|---|---|
| $x^2$ | $x^2=(x^2+1)-1$ | $-1$ |
| $x^3$ | $x\cdot x^2$, tức $x\cdot(-1)$ | $-x$ |
| $x^4$ | $x^2\cdot x^2$, tức $(-1)(-1)$ | $1$ |
| $(1+x)^2$ | $1+2x+x^2$, tức $1+2x-1$ | $2x$ |

Ở đây ta đã nhân các lớp kề với nhau. Có được phép không? Lại để hai người cùng thử. Một người lấy $p$, người kia lấy $p+g\cdot m$. Nhân với $q$ thì được $pq$ và $pq+gq\cdot m$. Hai kết quả vẫn hơn kém nhau một bội của $m$, nên cả hai người được cùng một lớp kề.

![Hình 6. Các phần dư a + bx vẽ thành điểm. Nhân với x thì 1 thành x, rồi thành −1, rồi thành −x, rồi quay về 1.](figs/06-vi.svg)

Có thể bạn đã gặp chữ $i$ với $i^2=-1$, và được dặn là cứ tin vào nó. Lớp kề của $x$ làm đúng những gì $i$ làm. $\mathbb R[x]/(x^2+1)$ là một bản sao của các số phức. Không ai phải tin gì cả. Ta chỉ thỏa thuận với nhau sẽ không nhìn thấy khác biệt nào.

## Con đường đã đi

![Hình 7. Từ việc đếm những kệ vô tận đến một loại số mới.](figs/07-vi.svg)

Gần tối, Oliver phát hiện gian kho còn một cửa sau không có khóa. Cửa ấy dẫn vào một phòng nhỏ chẳng có gì bên trong. Sau đó là ba gian phòng lớn liền nhau, rồi lại một phòng nhỏ chẳng có gì bên trong.

Hai gian phòng hai bên biết được gì về gian phòng ở giữa?

## Bí mật toán học

> **Định nghĩa.** Đối chiều của không gian con $W$ trong $V$ là $\operatorname{codim}W=\dim V/W$. Không gian con có đối chiều $1$ gọi là một siêu phẳng.
>
> **Phương trình.** Một không gian con có đối chiều $k$ khi và chỉ khi nó là hạt nhân của một ánh xạ tuyến tính từ $V$ lên $F^k$. Với $U\subseteq W\subseteq V$ ta có $\dim V/U=\dim V/W+\dim W/U$.
>
> **Phần dư.** Cho $m$ là đa thức bậc $d\ge1$ trên trường $F$. Khi đó các lớp kề của $1,x,\dots,x^{d-1}$ là một cơ sở của $F[x]/(m)$, nên $\operatorname{codim}(m)=d$.

Ở đây $V$ là một không gian vector trên trường $F$, có số chiều hữu hạn hay không đều được. $F^k$ là không gian các danh sách $k$ số lấy từ $F$, với $k$ là số tự nhiên, kể cả $0$. $F[x]$ là không gian mọi đa thức, và $(m)$ là không gian con gồm mọi bội của $m$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vô tận trừ vô tận | Ba phép trừ, ba kết quả | Nhớ rằng không trừ được như thế |
| $\operatorname{codim}W=\dim V/W$ | Ba ổ khóa trên cửa kho | Đo phần còn thiếu |
| Điều kiện độc lập | Ổ thứ tư tự quay | Biết một phương trình lấy đi bao nhiêu |
| Siêu phẳng | Một ổ khóa | Một phương trình, trong số chiều nào cũng được |
| $1+1+1=3$ | Đi qua từng ổ khóa một | Cộng đối chiều dọc theo dãy lồng nhau |
| Phần dư | $x^3$ và $6x^2-11x+6$ | Đặt tên cho mỗi lớp kề của $(m)$ |
| $\mathbb R[x]/(x^2+1)$ | $x^2$ và $-1$ chung một bóng | Dựng các số phức |

## Thử nghĩ xem

1. Một cánh cửa có ba ổ khóa $p(1)=p(2)$, $p(2)=p(3)$ và $p(1)=p(3)$. Các công thức qua được có đối chiều bao nhiêu?
2. Tìm phần dư của $x^4+x+1$ khi chia cho $x^2+1$.
3. Những công thức $a+bx+cx^2+\dots$ nào có đồ thị đi qua $0$ tại $x=0$ và nằm ngang ở đó, tức là $a=0$ và $b=0$? Đối chiều là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Đối chiều là 2. Điều kiện thứ ba suy ra từ hai điều kiện đầu. Hai điều kiện đầu thì độc lập: chìa thứ nhất qua được ổ thứ hai mà không qua ổ thứ nhất, còn chìa thứ ba qua được ổ thứ nhất mà không qua ổ thứ hai. 2. $x^4$ có phần dư $1$, nên ta được $1+x+1=2+x$. Thử lại: $(x^2+1)(x^2-1)=x^4-1$, và $x^4-1+2+x=x^4+x+1$. 3. Đó là các bội của $x^2$. Hai số $a$ và $b$ có thể lấy giá trị tùy ý, nên ánh xạ $p\mapsto(a,b)$ đi lên cả $\mathbb R^2$, và đối chiều là 2.
:::

## Ghi chú lịch sử

**Chín điểm cho hai đường cong.** Trong cuốn sách về các đường cong in năm 1750, Gabriel Cramer đếm xem cần bao nhiêu điểm để xác định một đường cong bậc $n$. Công thức $\tfrac12n^2+\tfrac32n$ của ông cho 9 điểm với đường cong bậc 3. Nhưng hai đường cong như thế có thể gặp nhau tại 9 điểm, điều ông biết nhờ một định lý của Maclaurin. Vậy 9 điểm phải xác định một đường cong, thế mà lại có hai đường đi qua. Người ta gọi đó là nghịch lý Cramer, và lời giải thích của chính ông không đúng. Nói theo cách của chúng ta: chín điều kiện chưa chắc đã độc lập, và khi ấy có một ổ khóa chẳng lấy đi gì. Cuối năm 1751, Cramer ốm vì làm việc quá sức và vì ngã xe ngựa. Ông rời Geneva đi miền nam nước Pháp và mất ở dọc đường.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gabriel Cramer", MacTutor History of Mathematics Archive.*
