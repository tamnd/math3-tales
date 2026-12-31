---
title: Cái sàn thiếu một ô
form: 2
quote: "Tôi đã quyết định cột đèn đứng ở đâu. Tôi đã quyết định việc này mười một lần."
by: "Ông giữ đèn"
---

Oliver đã đếm số khối đá của cầu thang ba lần, và được ba đáp số. Ở bậc $1$ có một khối, ở bậc $2$ có hai khối, ở bậc $3$ có ba khối, cứ thế cho đến bậc $100$. Lần nào cũng vậy, đếm đến một chỗ nào đó là cậu hắt hơi. "Thế thì phải đếm lại," cậu nói, rồi ngước nhìn vách đá, mặt rầu rầu.

Alice thì ngồi lại trong bếp ông giữ đèn với một bát đường viên. Cô bé xếp một cầu thang nhỏ từ bậc $1$ đến bậc $5$, rồi xếp thêm một cái y như thế. Cô lật ngược cái thứ hai và đẩy sát vào cái thứ nhất.

![Hình 1. Hai cầu thang, mỗi cái đến bậc 5. Ghép lại thì thành một bức tường không có khe hở.](figs/01-vi.svg)

Hai cái khớp nhau. Chỗ nào cầu thang thứ nhất có một viên thì cầu thang thứ hai có năm, chỗ nào cái thứ nhất có hai thì cái thứ hai có bốn, nên cột nào cũng cao sáu viên. Bức tường rộng $5$, cao $6$, tức là $30$ viên, và một cầu thang là một nửa, $15$ viên. Với cầu thang trong vách đá, bức tường rộng $100$ và cao $101$. Vậy cầu thang có $100\cdot101/2=5050$ khối đá, và chẳng ai phải hắt hơi.

::: {.verse}
**Cầu thang lộn ngược**

| Một cầu thang, mép răng cưa,
| Đếm đi đếm lại vẫn chưa rõ gì.
| Lấy thêm cái nữa y xì,
| Lật đầu xuống đất, ghép thì vừa nhau.
| Cao đem nhân rộng, thật mau,
| Chia đôi là hết chuyện đau cái đầu.
:::

Với cầu thang lên đến bậc $n$, bức tường rộng $n$ và cao $n+1$. Vậy khẳng định của ta là $1+2+\dots+n=\frac{n(n+1)}2$.

## Chỉ phần mới thêm vào

Không phải lúc nào ta cũng có sẵn một bức tranh hay như thế. Nhưng còn một cách khác để biết chắc. Trên cầu thang trong vách đá, bậc nào cũng có một ngọn đèn, và khi đèn đã nóng thì cánh tay đồng của đèn thắp ngọn kế. Vậy cả dãy sẽ cháy nếu chắc chắn được hai điều: ngọn đầu cháy, và *nếu* một ngọn cháy thì ngọn kế cũng cháy. Chứng minh kiểu này là chứng minh bằng **quy nạp**.

Ta treo ở bậc $n$ khẳng định về cầu thang lên đến bậc $n$. Đến bậc $1$ thì có một khối đá, và $\frac{1\cdot2}2=1$. Ngọn đèn đầu cháy.

Về cánh tay, giả sử khẳng định đúng cho cầu thang đến bậc $5$, tức là có $15$ khối. Có phải đếm lại từ đầu cầu thang đến bậc $6$ không? Không, chỉ có một cột mới gồm sáu khối, và $15+6=21$. Khẳng định cũng hứa $\frac{6\cdot7}2=21$.

![Hình 2. Từ bậc 5 sang bậc 6. Những khối nhạt màu đã đếm rồi, chỉ cộng thêm cột mới.](figs/02-vi.svg)

Từ bậc $k$ nào cũng làm được như thế. *Nếu* cầu thang đến bậc $k$ có $\frac{k(k+1)}2$ khối thì cột mới mang thêm $k+1$ khối, và

$$\frac{k(k+1)}2+(k+1)=\frac{k(k+1)+2(k+1)}2=\frac{(k+1)(k+2)}2.$$

Đó là điều khẳng định nói về bậc $k+1$. Vậy cánh tay hoạt động ở mọi bậc, và mọi ngọn đèn đều cháy. Trong phép cộng ấy, ta không phải động đến phần cũ. Giả thiết quy nạp, tức là phần "nếu", đã lo xong, và ta chỉ phải làm với phần mới thêm vào.

Giáo sư Abel viết cái khuôn ấy lên tường bếp thành bốn dòng.

1. Nói ra khẳng định cho số $n$, và nói rõ kể từ số nào.
2. Thử ở số đầu tiên.
3. Viết ra điều được dùng, là khẳng định cho $k$, và điều phải có, là khẳng định cho $k+1$.
4. Đi từ khẳng định cho $k$ đến khẳng định cho $k+1$, và nói rõ đã dùng khẳng định cho $k$ ở chỗ nào.

Nếu dòng 4 không hề dùng đến khẳng định cho $k$ thì hoặc không cần quy nạp, hoặc có chỗ nào đó sai. Họ thử cái khuôn ấy với tổng của những số cứ gấp đôi mãi.

1. Từ $n=0$ trở đi, $1+2+4+\dots+2^n=2^{n+1}-1$.
2. Với $n=0$, tổng chỉ có số $1$, và $2^1-1=1$.
3. Được dùng: $1+2+\dots+2^k=2^{k+1}-1$. Phải có: tổng dài hơn một số thì bằng $2^{k+2}-1$.
4. Phần mới là số $2^{k+1}$. Vậy tổng dài hơn bằng $(2^{k+1}-1)+2^{k+1}$. Hai lần $2^{k+1}$ là $2^{k+2}$, nên còn lại $2^{k+2}-1$.

Thử bằng số: $1+2+4+8=15$, số mới là $16$, và $15+16=31=32-1$. Hai khẳng định nữa cũng làm được như thế.

| Khẳng định, và từ đâu trở đi | Ngọn đèn đầu | Phần mới | Vì sao khớp |
|---|---|---|---|
| Từ $n=1$ trở đi, tổng $n$ số lẻ đầu tiên là $n^2$ | $1=1^2$ | số lẻ kế tiếp; sau $2k-1$ là $2k+1$ | $k^2+2k+1=(k+1)^2$ |
| Từ $n=0$ trở đi, $4^n-1$ chia hết cho $3$ | $4^0-1=1-1=0=3\cdot0$ | $4^{k+1}$ là $4^k$ thêm $3\cdot4^k$ | $4^{k+1}-1=(4^k-1)+3\cdot4^k$, và cả hai số hạng đều chia hết cho $3$ |

Khẳng định thứ nhất trong bảng còn nhìn thấy được. Lấy một số lẻ ô vuông nhỏ, ta xếp được một chữ L, ôm vừa quanh một hình vuông và biến hình vuông ấy thành hình vuông kế tiếp.

![Hình 3. Năm số lẻ đầu tiên xếp thành những chữ L: 1, 3, 5, 7 và 9 ô vuông nhỏ làm nên hình vuông 5 nhân 5.](figs/03-vi.svg)

## Mọi chiếc mũ đều cùng màu

Đến lượt Oliver muốn chứng minh một điều của riêng mình. *Trong bất cứ chồng mũ nào, tất cả các mũ đều cùng màu.* Với chồng một chiếc thì đúng, vậy ngọn đèn đầu cháy. Giả sử điều ấy đúng với các chồng $k$ chiếc, và lấy một chồng $k+1$ chiếc. Để chiếc đầu sang một bên. Còn lại $k$ chiếc, nên chúng cùng màu. Trả chiếc đầu về chỗ, rồi để chiếc cuối sang một bên. Lại có $k$ chiếc cùng màu. Những chiếc ở giữa có mặt cả hai lần, nên chiếc đầu và chiếc cuối cùng màu với những chiếc ở giữa, và tất cả đều giống nhau.

Trên móc đang treo chiếc mũ nâu của ông giữ đèn, và ngay cạnh đó là chiếc mũ xanh của Oliver. Vậy một trong những dòng ở trên phải sai. Dòng nào?

Những dòng ấy nhắc đến các chiếc mũ ở giữa. Trong chồng ba chiếc thì có một chiếc như thế, và lập luận ấy ổn. Trong chồng hai chiếc thì không có chiếc nào. Bỏ chiếc đầu thì chỉ còn chiếc cuối, bỏ chiếc cuối thì chỉ còn chiếc đầu, và không có gì nối hai chiếc ấy với nhau.

![Hình 4. Theo giả thiết, mỗi nhóm được khoanh chỉ có một màu. Với ba chiếc mũ, chiếc ở giữa nằm trong cả hai nhóm, nên tất cả cùng màu với chiếc ấy. Với hai chiếc thì không chiếc nào nằm trong cả hai nhóm, và một chiếc nâu, một chiếc xanh cũng được.](figs/04-vi.svg)

Vậy cánh tay từ đèn số $1$ sang đèn số $2$ bị gãy, còn mọi cánh tay sau đó vẫn tốt. Chỉ thế thôi cũng đủ để từ số $2$ trở đi tất cả tối om. Bước quy nạp phải thực hiện được với mọi $k$ kể từ ngọn đèn đầu, và $k$ nhỏ nhất chính là số nên thử.

## Cái sàn không lần nào giống lần nào

Trên cao, cầu thang có một chiếu nghỉ với cái sàn $8$ nhân $8$ ô vuông. Một cột đèn sẽ đứng trên một trong các ô ấy. Còn $63$ ô kia phải lát gạch, mà ông giữ đèn chỉ có một loại: gạch chữ L, mỗi viên gồm ba ô vuông. Ông có $21$ viên, và $3\cdot21=63$.

Ông cũng đã quyết định cột đèn đứng ở đâu. Đến tối ông quyết định lại, và đó là một ô khác.

Số viên vừa đủ không có nghĩa là xếp được. Oliver thử với cột đèn đứng ở một chỗ. Cuối cùng còn ba ô chưa lát, mỗi ô ở một góc sàn, còn cậu thì cầm một viên gạch không biết đặt vào đâu. Vừa lúc đó ông giữ đèn đi ngang qua, và ông lại đổi ý.

![Hình 5. Chiếu nghỉ, cột đèn, và một viên gạch chữ L. Cột đèn đứng ở ô nào trong 64 ô cũng được.](figs/05-vi.svg)

Cứ thử mãi thì không xong, vì có đến $64$ chỗ cho cột đèn. Alice bắt đầu với một cái sàn nhỏ đến mức không thể lát sai. Sàn $2$ nhân $2$ có cột đèn thì còn ba ô, và ba ô ấy làm thành một chữ L. Một viên gạch là xong, cột đèn đứng ở đâu cũng vậy.

Tiếp theo là sàn $4$ nhân $4$. Cô cắt sàn làm bốn phần, mỗi phần $2$ nhân $2$. Cột đèn đứng trong một phần, nên phần ấy đã là một cái sàn nhỏ thiếu một ô. Ba phần kia còn nguyên. Làm sao để mỗi phần ấy cũng thiếu một ô? *Bạn hãy nghĩ một lát trước khi xem hình.*

![Hình 6. Một viên gạch chữ L đặt quanh tâm lấy của mỗi phần còn nguyên một ô. Bây giờ cả bốn phần đều thiếu một ô.](figs/06-vi.svg)

Ta đặt một viên gạch quanh tâm, sao cho viên ấy phủ một ô của mỗi phần còn nguyên. Khi đó có bốn cái sàn $2$ nhân $2$, cái nào cũng thiếu một ô, mà những cái như thế thì ta biết làm rồi. Tất cả là $1+4\cdot1=5$ viên.

Sàn $8$ nhân $8$ cũng được cắt như vậy thành bốn phần $4$ nhân $4$. Một viên đặt quanh tâm, và mỗi phần là một cái sàn ta làm được với $5$ viên. Cộng lại là $1+4\cdot5=21$. Đó là cánh tay: *nếu* làm được mọi cái sàn có cạnh $2^k$, với ô thiếu nằm ở bất cứ đâu, thì làm được mọi cái sàn có cạnh dài gấp đôi. Các cạnh ở đây là $2$, $4$, $8$, $16$ và cứ thế, tức là các lũy thừa của $2$, vì ta bắt đầu từ $2$ và lần nào cũng gấp đôi. Về sàn cạnh $6$ hay cạnh $10$ thì chứng minh này không nói gì.

| Cạnh của sàn | Số ô phải lát | Số viên gạch |
|---:|---:|---:|
| $2$ | $4-1=3$ | $1$ |
| $4$ | $16-1=15$ | $1+4\cdot1=5$ |
| $8$ | $64-1=63$ | $1+4\cdot5=21$ |
| $16$ | $256-1=255$ | $1+4\cdot21=85$ |

![Hình 7. Cả chiếu nghỉ với 21 viên gạch, lát theo quy tắc trên. Viên đậm màu nhất được đặt đầu tiên.](figs/07-vi.svg)

## Hứa nhiều hơn

Lúc đầu Oliver chỉ muốn hứa ít thôi. Cậu định nói là làm được nếu cột đèn đứng ở giữa, tức là ở một trong bốn ô quanh tâm. Nghe có vẻ dễ hơn. Nhưng hãy nhìn các phần sau lần cắt đầu tiên. Trong phần nào ô thiếu cũng nằm ở góc, mà lời hứa của cậu không nói gì về góc, nên cậu chẳng có gì để dùng.

Alice đã hứa cho *mọi* vị trí, nên cô dùng được lời hứa ấy cả khi ô thiếu nằm ở góc. Khi làm quy nạp, khẳng định rộng hơn có khi lại dễ hơn, vì khẳng định cho $k$ chính là thứ ta có trong tay để làm việc.

## Con đường đã đi

![Hình 8. Cái gì dựa vào cái gì. Hai ý của câu chuyện này nói về bước quy nạp, và một ý nói về khẳng định.](figs/08-vi.svg)

::: {.verse}
**Ô nào cũng được**

| Ông ưng chỗ nọ, chỗ kia,
| Sàn đem cắt bốn, cứ chia dần dần.
| Viên đầu đặt giữa, một lần
| Lấy ba ô nhỏ, mỗi phần một thôi.
| Phần nào cũng thiếu ô rồi,
| Lại đem cắt bốn, lại ngồi lát thêm.
:::

Rốt cuộc gạch vẫn không đủ, vì Oliver đã ngồi lên một viên. Ông giữ đèn viết thư cho thợ làm gạch. Tiền tem là $23$ xu, mà trong ngăn kéo của ông có cả đống tem, chỉ có loại bốn xu và loại năm xu. Dùng những con tem ấy có trả được $23$ xu không? Và những số tiền nào thì không bao giờ trả được?

## Bí mật toán học

> **Cách viết một chứng minh quy nạp.** Nói ra $P(n)$ và số đầu tiên $m$. Chứng tỏ $P(m)$. Rồi lấy một số $k\ge m$ bất kỳ, giả sử $P(k)$, và từ đó suy ra $P(k+1)$. Khi ấy $P(n)$ đúng với mọi $n\ge m$.
>
> **Ba tổng.** Với mỗi số tự nhiên $n\ge1$
> $$\begin{gathered}1+2+3+\dots+n=\frac{n(n+1)}2,\\ 1+3+5+\dots+(2n-1)=n^2,\\ 1+2+4+\dots+2^n=2^{n+1}-1.\end{gathered}$$
>
> **Cái sàn.** Với mỗi $n\ge1$, một cái sàn $2^n$ nhân $2^n$ ô vuông, bỏ đi một ô tùy ý, có thể lát kín bằng gạch chữ L gồm ba ô. Cần $\frac{4^n-1}3$ viên.

Dấu ba chấm nghĩa là "cứ thế tiếp tục". $2n-1$ là số lẻ mang số thứ tự $n$: với $n=1$ đó là $1$, với $n=5$ đó là $9$. $4^n$ là số ô của cả cái sàn, vì $2^n\cdot2^n=4^n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai cầu thang | Bức tường $n$ nhân $n+1$ | Tính tổng các số từ $1$ đến $n$ |
| Chỉ phần mới thêm vào | Thêm một cột khối đá | Bước quy nạp dùng kết quả cũ, không làm lại |
| Bốn dòng | Cái khuôn trên tường bếp | Một chứng minh mà người khác kiểm tra được |
| Thử bước nhỏ nhất | Hai chiếc mũ không có chiếc ở giữa | Tìm ra cánh tay bị gãy |
| Một viên quanh tâm | Bốn phần, phần nào cũng thiếu một ô | Một bài toán lớn thành bốn bài nhỏ cùng loại |
| Hứa nhiều hơn | Cột đèn ở ô bất kỳ | Khẳng định mạnh hơn cho giả thiết mạnh hơn |

## Thử nghĩ xem

1. Sàn $32$ nhân $32$ thiếu một ô cần bao nhiêu viên gạch chữ L? Hãy dùng dòng cuối của bảng.
2. Hãy chứng tỏ bằng quy nạp rằng $(1+x)^n$ ít nhất bằng $1+nx$, nếu $x$ là một số có $1+x\ge0$. Bạn cần $1+x\ge0$ ở chỗ nào?
3. Với mỗi $n\ge1$, giả sử khẳng định là $1+2+\dots+n=\frac{n(n+1)}2+7$. Hãy thử cánh tay và ngọn đèn đầu. Bạn nhận ra điều gì?

::: {.answers}
**Lời giải.** 1. Cắt thành bốn sàn $16$ nhân $16$, và đặt một viên quanh tâm: $1+4\cdot85=341$. 2. Với $n=0$ thì cả hai vế đều là $1$. Trong bước quy nạp ta nhân với $1+x$, và quan hệ "ít nhất bằng" được giữ nguyên vì $1+x$ không âm. Vậy $(1+x)^{k+1}$ ít nhất bằng $(1+kx)(1+x)=1+(k+1)x+kx^2$, mà $kx^2$ không âm. Với $x=-3$ và $n=5$ thì khẳng định sai: $-32$ nhỏ hơn $-14$. 3. Cánh tay hoạt động: cả hai vế đều cộng thêm $k+1$, còn số $7$ giữ nguyên. Nhưng ngọn đèn đầu tối, vì $1$ không bằng $8$. Chỉ có cánh tay tốt thì chưa chứng minh được gì.
:::

## Ghi chú lịch sử

**Vị tu sĩ và các số lẻ.** Francesco Maurolico là nhà toán học ở Sicily, và từ năm 1550 là tu sĩ dòng Biển Đức. Năm 1557 ông viết hai quyển về số học, về sau mới được in, và trong quyển thứ nhất ông đánh số các mệnh đề rồi đi từ mệnh đề này sang mệnh đề sau. Mệnh đề XIII nói rằng một số chính phương cộng với số lẻ đi liền sau thì thành số chính phương kế tiếp. Mệnh đề XV nói rằng tổng $n$ số lẻ đầu tiên là số chính phương mang số thứ tự $n$. Ông thử vài trường hợp, rồi dùng mệnh đề XIII để đi từ mỗi trường hợp sang trường hợp kế. Có người gọi đó là chứng minh quy nạp thật sự đầu tiên. Số lẻ ông thêm vào ở mỗi bước chính là một chữ L của chúng ta.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Francesco Maurolico", MacTutor History of Mathematics Archive.*

**Chăm nom và cho ăn.** Solomon Golomb thích câu đố, trong đó có câu đố về những quân đô-mi-nô xếp trên bàn cờ. Mỗi quân đô-mi-nô phủ hai ô. Nếu một miếng phủ ba ô, bốn ô, năm ô thì sao? Ông gọi những miếng ấy là polyomino. Tháng 11 năm 1953 ông nói về chúng ở Câu lạc bộ Toán học Harvard, rồi viết về chúng bài nghiên cứu đầu tiên của mình. Sau này ông kể rằng ông thấy mình "bị buộc phải chăm nom và cho chúng ăn, không rút lui được nữa". Những miếng gồm bốn ô đã gợi ý cho trò chơi Tetris. Viên gạch chữ L của ông giữ đèn là một trong những miếng gồm ba ô.

*Nguồn: Stephen Wolfram, "Solomon Golomb (1932-2016)", ngày 25 tháng 5 năm 2016, writings.stephenwolfram.com.*
