---
title: Một lần gá cho cả thùng
form: 2
quote: "Họ cho chúng tôi chung một cái thùng, chung một cái nắp, chung một cái nhãn, rồi lại ngạc nhiên khi chúng tôi đòi có chung một ý kiến."
by: "Ba cái phôi, khai với hải quan"
---

Ngoài hộp đề chữ TRÀ, nhưng khi bác thợ tiện dốc ngược hộp xuống thì chỉ có mùi thơm rơi ra, cùng ba cánh trà.

Bác nhẩm tính. Mỗi lần gá tốn một cốc trà, vì gá xong thì trà cũng vừa cạn, và xưa nay hai việc ấy bao giờ cũng đi đôi. Còn đúng một cốc, may là cốc đầy. Mà trong thùng có ba cái phôi.

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad C=\begin{pmatrix}5&3\\3&5\end{pmatrix}$$

Cả ba đều đối xứng, nên theo định lý phổ, cái nào cũng có một bộ gá tốt, gồm các thanh vuông góc nằm trên những đường nó giữ nguyên. Còn ba bộ gá ấy có trùng nhau hay không thì định lý không nói.

## Một cặp thanh cho cả ba

Alice thử bằng phấn trước khi ai kịp động vào máy tiện. Cú đẩy $(1,1)$ thành $(3,3)$ ở máy thứ nhất, $(1,1)$ ở máy thứ hai và $(8,8)$ ở máy thứ ba. Cú đẩy $(1,-1)$, vuông góc với nó, cũng ở yên trên đường của mình trong cả ba máy.

| Thanh | Số của $A$ | Số của $B$ | Số của $C$ |
|---|---:|---:|---:|
| dọc theo (1, 1) | 3 | 1 | 8 |
| dọc theo (1, −1) | 1 | −1 | 2 |

![Hình 1. Một cặp thanh cho ba cỗ máy. Mũi tên xanh là (1, 1), mũi tên cam là (1, −1). Chẳng hạn "A: 3" là chỗ máy A đưa (1, 1) đến, xa gấp ba.](figs/01-vi.svg)

Bác thợ tiện gá một lần, chỉ thay phôi, và uống thật chậm. Cả ba lần mặt trà đều phẳng lặng.

"Được thế là vì cái nào cũng có dấu phấn," Oliver bảo. Trong thùng còn chỗ, nên cậu bỏ thêm vào một cái phôi thứ tư, cũng có dấu hẳn hoi.

$$D=\begin{pmatrix}1&0\\0&3\end{pmatrix}$$

Nó giữ nguyên đường của hai mặt số cũ. Nhưng trên hai thanh này, nó biến $(1,1)$ thành $(1,3)$, mà điểm ấy không nằm trên đường. Mặt trà gợn vòng ngay lập tức. Hai thanh vuông góc thật, nhưng đó mới là một nửa điều cốc trà thử: cỗ máy còn phải giữ nguyên đường của từng thanh, mà $D$ thì không giữ nguyên đường nào trong hai đường này. Bác thợ tiện cứu cốc trà bằng cách uống cạn.

## Phấn rẻ hơn trà

Giờ thì hết trà, nên phải biết trước khi gá rằng những máy nào hợp nhau. Giả sử hai cỗ máy có chung một bộ gá, chẳng hạn $A$ và $C$. Khi ấy trên mỗi thanh, chúng chỉ nhân với một con số. Nhân $3$ rồi nhân $8$, hay nhân $8$ rồi nhân $3$, đằng nào cú đẩy cũng dài gấp $24$ lần. Trên thanh nào cũng thế thì cú đẩy nào cũng thế, vì mỗi cú đẩy là tổng của các mảnh nằm trên các thanh. Cho nên với những máy có chung bộ gá, dùng máy nào trước cũng được.

Điều này thử được ngay trên các mặt số cũ, chẳng cần thanh nào.

| Hai máy, cú đẩy (1, 0) | Máy ghi trước chạy trước | Máy kia chạy trước |
|---|---|---|
| $A$ và $B$ | (2, 1), rồi (1, 2) | (0, 1), rồi (1, 2) |
| $A$ và $C$ | (2, 1), rồi (13, 11) | (5, 3), rồi (13, 11) |
| $B$ và $C$ | (0, 1), rồi (3, 5) | (5, 3), rồi (3, 5) |
| $B$ và $D$ | (0, 1), rồi (0, 3) | (1, 0), rồi (0, 1) |

![Hình 2. Máy B đổi hai mặt số cho nhau, máy D làm số thứ hai lớn gấp ba. Thứ tự có ảnh hưởng.](figs/02-vi.svg)

Ở hàng cuối, hai kết quả khác nhau. Thế thì $B$ và $D$ không có bộ gá chung, khỏi ai phải mất công tìm. Với ba cặp đầu, cú đẩy $(0,1)$ cũng cho hai kết quả bằng nhau, và như thế là đúng cho mọi cú đẩy. Hai cỗ máy mà dùng máy nào trước cũng cho cùng kết quả thì gọi là **giao hoán**.

::: {.verse}
**Phôi thứ tư**

| Dấu tôi cũng có hẳn hoi,
| Hai thanh thẳng thớm, một đời chạy êm.
| Bỏ chung thùng nọ, xếp thêm,
| Ba anh nằm chéo, tôi chêm thế nào?
| Cốc trà gợn sóng lao xao,
| Tôi về giá cũ, đứng chào ba anh.
| Cái nào cũng tốt, cũng lành,
| Chỉ thay thứ tự đã thành khác ngay.
:::

## Còn chiều ngược lại

Có chung bộ gá thì giao hoán. Ngược lại, giao hoán thì có chung bộ gá không? Oliver tìm được hai phôi ba mặt số có vẻ trả lời là không.

$$E=\begin{pmatrix}3&0&0\\0&3&0\\0&0&1\end{pmatrix},\qquad F=\begin{pmatrix}0&1&0\\1&0&0\\0&0&5\end{pmatrix}$$

Hai máy giao hoán: $F$ đổi chỗ hai số đầu trước khi chúng lớn gấp ba hay sau đó thì cũng như nhau. Oliver đặt các thanh cho $E$ lên ba mặt số, thế là đúng, rồi đặt $F$ lên cùng những thanh ấy. Nhưng $F$ đưa $(1,0,0)$ đến $(0,1,0)$, văng hẳn ra khỏi thanh.

"Trên giấy thì hợp," cậu bảo, "lên máy tiện thì không."

Alice hỏi vì sao cậu lại chọn đúng ba thanh ấy. Cỗ máy $E$ kéo mọi cú đẩy $(a,b,0)$ dài gấp ba, bất kể $a$ và $b$ là gì. Cả mặt phẳng của hai mặt số đầu là căn phòng của nó dành cho số $3$. Giáo sư Abel gọi một căn phòng như thế là **không gian riêng** ứng với số $3$: mọi cú đẩy được máy nhân với $3$, cùng với vector 0. Trong phòng này thanh nào cũng hợp với $E$, và Oliver chỉ lấy hai thanh đầu tiên cậu nhìn thấy.

Còn $F$ thì không bao giờ dẫn ra khỏi căn phòng ấy. Nó biến $(a,b,0)$ thành $(b,a,0)$. Lý do nằm ngay ở chỗ hai máy giao hoán. Nếu $E$ kéo cú đẩy $\mathbf v$ dài gấp ba thì

$$E(F\mathbf v)=F(E\mathbf v)=F(3\mathbf v)=3\,F\mathbf v.$$

Nghĩa là $E$ cũng kéo $F\mathbf v$ dài gấp ba, và $F\mathbf v$ lại ở trong phòng. Thế nên ta có thể đóng cửa lại và tìm các đường của $F$ ngay bên trong. Đó là $(1,1,0)$ với số $1$, và $(1,-1,0)$ với số $-1$. Thanh thứ ba vẫn nằm trên $(0,0,1)$, và bây giờ bộ gá hợp với cả hai máy.

![Hình 3. Căn phòng của E dành cho số 3, nhìn từ trên xuống. Ở đây cặp thanh nào cũng hợp với E, nhưng chỉ cặp màu xanh hợp với cả F.](figs/03-vi.svg)

Với thùng máy có dấu nào mà hai máy bất kỳ đều giao hoán thì cũng làm như thế. Có ba bước.

Bước thứ nhất, ta lấy một máy có nhiều hơn một con số. Nó chia không gian thành các phòng, mỗi con số một phòng, và theo định lý phổ thì các phòng vuông góc với nhau. Các phòng của $E$ là mặt phẳng dành cho số $3$ và đường của $(0,0,1)$ dành cho số $1$.

Bước thứ hai, ta xem những máy còn lại. Theo phép tính ở trên, chúng giữ nguyên các phòng ấy, nên khi các thanh nằm trong các phòng thì tấm biển của chúng rời ra thành từng khối. Tấm biển của $F$ có khối $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ cho mặt phẳng và khối $5$ cho đường thẳng. Khối nào cũng lại có dấu phấn. Đó là vì hai tấm biển gồm các khối thì nhân với nhau theo từng khối, nên nếu cả cỗ máy giao hoán với máy bạn thì mỗi khối cũng giao hoán với khối bạn của nó.

Bước thứ ba, trong mỗi phòng bây giờ lại có một thùng máy có dấu, giao hoán với nhau, chỉ là ít mặt số hơn, và ta bắt đầu lại từ bước thứ nhất. Khi trong một phòng máy nào cũng chỉ nhân với một con số thì ở đó thanh vuông góc nào cũng dùng được. Mỗi lần mặt số lại ít đi, nên việc này phải kết thúc, dù trong thùng có bao nhiêu máy đi nữa.

## Nhìn một lần là đủ

Bác thợ tiện muốn biết có thể bớt cả việc đi từ phòng này sang phòng khác hay không. Alice cho hai máy chạy cùng lúc rồi cộng hai câu trả lời.

$$E+F=\begin{pmatrix}3&1&0\\1&3&0\\0&0&6\end{pmatrix}$$

Trên các thanh chung, nó có các số $3+1=4$, $3-1=2$ và $1+5=6$. Ba số khác nhau cả, nên máy tổng chỉ giữ nguyên đúng ba đường ấy, và ta không thể lấy nhầm cặp thanh như Oliver đã lấy với $E$. Ai tìm được các đường của máy tổng là có các thanh cho cả hai máy.

Oliver thì lấy hiệu của $A$ và $B$, vì các số nhỏ hơn. Hiệu ấy là $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. Cậu gá nó theo đủ mọi hướng, và lần nào nó cũng chạy êm. Thành ra nó không cho biết thanh nào mới hợp với $A$ và $B$. Trên đường thứ nhất, hai số $3$ và $1$ có hiệu $2$, trên đường thứ hai, $1$ và $-1$ cũng có hiệu $2$, thế là hai đường bị trộn thành một mặt phẳng.

![Hình 4. Các số của E + cF trên ba thanh chung. Chỗ nào hai đường cắt nhau thì máy trộn giấu đi một điều gì đó. Điều này xảy ra khi c = 0, 1/3 và 1/2.](figs/04-vi.svg)

Những cách trộn hỏng như thế rất hiếm. Ta hãy cộng vào $E$ không phải $F$ mà là $c$ lần $F$, với $c$ là một số thực bất kỳ. Ở máy trộn $E+cF$, ba con số là $3+c$, $3-c$ và $1+5c$, và chỉ khi $c=0$, $c=\frac13$ hoặc $c=\frac12$ mới có hai số bằng nhau. Mọi giá trị khác của $c$ đều dùng được. Với hai máy nào như thế cũng vậy: khi $c$ thay đổi, mỗi con số chạy trên một đường thẳng, mà hai đường thẳng khác nhau chỉ cắt nhau nhiều nhất một lần.

## Một trăm tấm biển và ba cánh trà

Rồi một thùng lớn được chở đến, của người làm đu quay ngựa gỗ. Trong đó có một trăm tấm biển cho bốn cái ghế xếp thành vòng, và ở tấm nào thì mọi ghế cũng được đối xử như nhau. Chẳng hạn mỗi ghế nhận số của chính nó cộng hai lần số của ghế kế tiếp.

$$R=\begin{pmatrix}1&2&0&0\\0&1&2&0\\0&0&1&2\\2&0&0&1\end{pmatrix}$$

Bác thợ tiện nhìn cái hộp trà rỗng. Nhưng Alice thấy cả trăm tấm đều làm từ một động tác duy nhất: bước sang một ghế. Hai bước là làm động tác ấy hai lần, ba bước là ba lần. Cùng một động tác thì mấy lần trước, mấy lần sau cũng như nhau, nên chúng giao hoán, và các tổng của chúng cũng vậy. Thế là một bộ gá đủ cho cả thùng, và các thanh chính là các thanh của riêng bước ấy. Nếu bước ấy nhân mọi số với $z$ thì sau bốn ghế ta về chỗ cũ, nên $z^4=1$. Cho nên $z$ là $1$, $-1$, $i$ hoặc $-i$.

![Hình 5. Bốn thanh cho bốn cái ghế. Từ mỗi ghế sang ghế kế tiếp, con số được nhân với z.](figs/05-vi.svg)

| Thanh | Bước cho | $R$ cho |
|---|---:|---:|
| (1, 1, 1, 1) | $1$ | $1+2=3$ |
| (1, −1, 1, −1) | $-1$ | $1-2=-1$ |
| (1, i, −1, −i) | $i$ | $1+2i$ |
| (1, −i, −1, i) | $-i$ | $1-2i$ |

Các thanh này cũng vuông góc với nhau. Với hai thanh cuối, cây thước lấy số phức liên hợp ở dãy thứ nhất và cho $1\cdot1+(-i)(-i)+(-1)(-1)+i\cdot i=1-1+1-1=0$. Các cặp khác thử cũng như vậy.

Bác thợ tiện gá một lần và tiện một trăm tấm. Để làm việc ấy bác thả ba cánh trà cuối cùng vào nước nóng.

## Con đường đã đi

![Hình 6. Vì sao chỉ cần giao hoán là đủ.](figs/06-vi.svg)

Dưới đáy thùng còn một tờ đơn đặt thêm một cái phôi. Nó phải kéo $(1,1)$ dài gấp chín và để yên $(1,-1)$. Bác thợ tiện lắc đầu. Kéo gấp chín trong một lượt thì cái dây đai cũ chịu không nổi, phải chia thành hai lượt, lượt nào cũng như lượt nào. Một nửa của phép kéo gấp chín là kéo gấp mấy?

## Bí mật toán học

> **Các toán tử chuẩn tắc giao hoán:** cho $V$ là không gian tích vô hướng phức hữu hạn chiều và $\mathcal F$ là một tập hợp các toán tử chuẩn tắc trên $V$. Có một cơ sở trực chuẩn gồm những vector riêng chung của mọi toán tử trong $\mathcal F$ khi và chỉ khi $ST=TS$ với hai toán tử bất kỳ của $\mathcal F$. Với các toán tử tự liên hợp, điều này cũng đúng trên trường số thực.
>
> **Căn phòng được giữ nguyên:** nếu $ST=TS$ và $S\mathbf v=\lambda\mathbf v$ thì $S(T\mathbf v)=\lambda\,T\mathbf v$. Nghĩa là $T$ đưa mỗi không gian riêng của $S$ vào chính nó.
>
> **Tổng và tích:** nếu hai toán tử chuẩn tắc giao hoán thì tổng và tích của chúng cũng chuẩn tắc.
>
> **Máy trộn:** cho $S$ và $T$ là hai toán tử tự liên hợp giao hoán. Với mọi số thực $c$, trừ một số hữu hạn giá trị, mỗi vector riêng của $S+cT$ là vector riêng của cả $S$ lẫn $T$.
>
> **Ma trận xoay vòng (circulant, còn gọi là ma trận luân hoàn):** ma trận mà mỗi hàng là hàng trên dời sang phải một chỗ theo vòng tròn thì bằng $c_0I+c_1P+c_2P^2+\dots$ với $P$ là bước sang một ghế. Mọi ma trận xoay vòng cùng cỡ có chung các vector riêng $(1,z,z^2,\dots,z^{n-1})$ với $z^n=1$, và trị riêng ở đó là $c_0+c_1z+\dots+c_{n-1}z^{n-1}$.

Cách đọc các ký hiệu: $\mathcal F$ là cái thùng, trong đó có thể có vô hạn toán tử. $\lambda$ là một trị riêng của $S$. Theo các thanh chung, tổng và tích của hai toán tử chuẩn tắc giao hoán chỉ có số trên đường chéo chính, nên theo định lý phổ chúng cũng chuẩn tắc. Trong bước $P$, mỗi ghế nhận số của ghế kế tiếp. Bỏ chữ chuẩn tắc đi thì khẳng định thứ nhất sai: $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ giao hoán với chính nó mà không có cơ sở nào gồm các vector riêng. Hai phần của một toán tử chuẩn tắc $T=A+iB$, với $A$ và $B$ tự liên hợp, thì giao hoán, nên chỉ cần một máy trộn tốt $A+cB$ là tìm được các trục của $T$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Có thanh chung thì giao hoán | 3 nhân 8 bằng 8 nhân 3 | Thử bằng phấn trước khi gá |
| Giao hoán thì giữ nguyên các phòng | F ở lại trong mặt phẳng của E | Tìm thanh chung bên trong các phòng |
| Hai số bằng nhau thì còn quyền chọn | Oliver lấy hai thanh đầu tiên | Đừng quyết định quá sớm |
| Một máy trộn cho thấy tất cả | E + F với 4, 2 và 6 | Nhìn một lần thay cho nhiều lần |
| Mọi thứ làm từ một bước | Bốn cái ghế, một trăm tấm biển | Một bộ gá cho tất cả |

## Thử nghĩ xem

1. $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ và $A$ có giao hoán không? Nếu có, hãy tìm các thanh chung và các con số.
2. Tổng của $A$ và $B$ có hai số $4$ và $0$. Vì sao các đường của nó hợp với cả hai máy, dù một trong hai số là $0$?
3. Trong vòng bốn cái ghế, mỗi ghế nhận tổng số của hai ghế bên cạnh. Trên bốn thanh, cỗ máy này có những số nào? Ở mặt phẳng nào ta được chọn thanh tùy ý?

::: {.answers}
**Lời giải.** 1. Có, theo thứ tự nào tích cũng là $\begin{pmatrix}3&3\\3&3\end{pmatrix}$. Các thanh là $(1,1)$ và $(1,-1)$, mỗi thanh chia cho $\sqrt2$. Tấm thứ nhất có hai số $2$ và $0$, còn $A$ có $3$ và $1$. 2. Điều cần duy nhất là hai số khác nhau, mà $0$ cũng là một số như mọi số khác. 3. Hai ghế bên cạnh cách một bước và ba bước, nên con số là $z+z^3$. Đó là $2$, $-2$, $0$ và $0$. Trong mặt phẳng của hai thanh cuối, cỗ máy đưa mọi cú đẩy về vector 0, nên ở đó ta cũng có thể lấy hai thanh thực $(1,0,-1,0)$ và $(0,1,0,-1)$.
:::

## Ghi chú lịch sử

**Bu lông nào ê cu nấy.** James Nasmyth, thời trẻ từng làm việc cho kỹ sư Henry Maudslay, kể về những năm trước khi có ông. Ren của đinh vít chẳng theo quy tắc nào cả. Mỗi cặp bu lông và ê cu là "một món riêng biệt", không "có gì chung với hàng xóm". Vì thế phải đánh dấu xem ê cu nào thuộc về bu lông nào, và nếu để lẫn thì "phiền toái và tốn kém không sao kể xiết". Maudslay tự làm bộ ta rô và bàn ren hết sức cẩn thận, cất trong các ngăn kéo cạnh bàn thợ, thứ nào có chỗ của thứ ấy, rồi cắt ren theo một hệ thống duy nhất. Nasmyth gọi đó gần như là một cuộc cách mạng.

*Nguồn: James Nasmyth, "James Nasmyth, Engineer: An Autobiography", chương về thời gian làm việc với Maudslay. Project Gutenberg, văn bản số 476.*
