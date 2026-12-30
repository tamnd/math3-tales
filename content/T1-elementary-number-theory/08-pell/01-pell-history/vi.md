---
title: Thừa đúng một mét vuông
form: 2
quote: "Người quá cố lúc viết di chúc hoàn toàn minh mẫn. Còn phép tính của ông cụ thì chưa ai kiểm tra."
by: "Bà công chứng viên, giữa lần đọc thứ nhất và lần thứ hai"
---

Bản di chúc chỉ có hai câu, và bà công chứng viên đọc mỗi câu hai lần, vì theo kinh nghiệm của bà, chữ nào mới đọc có một lần thì vẫn còn kịp đổi ý. Bà nhỏ người, lúc nào cũng mang một chiếc ô xanh và một chiếc đồng hồ báo thức. Để đọc, bà đứng lên chiếc ghế vắt sữa dưới gốc lê, cho ai cũng nhìn rõ môi mình cử động.

Ông lão chủ trại đã để lại cả một ngọn đồi. Trên đồi có một nhà kho, một cây lê và sáu mươi mốt thửa ruộng vuông, thửa này bằng đúng thửa bên cạnh. Ai được hưởng tất cả, di chúc viết rõ: *Trang trại thuộc về người tìm được một thửa ruộng vuông lớn hơn sáu mươi mốt thửa ruộng vuông bằng nhau gộp lại đúng một mét vuông. Mọi cạnh đều là số mét nguyên.*

Ba người cháu đã đến, mỗi người mang theo thứ mình tin nhất. Người anh cả mang một sợi xích đo đất. Người thứ hai mang một bánh xe gắn vào gậy, cứ lăn được một mét lại kêu tách một tiếng. Người em út đo bằng bước chân, trong đôi ủng mua cho ai đó to hơn. Còn Oliver và Alice chỉ ghé qua ngắm cây lê, thế là được giao cho viên phấn.

Trên đời có thửa ruộng nào như vậy không? Nếu có thì tìm bằng cách nào?

## Chín bằng hai lần bốn, thêm một

Alice muốn làm quen với câu hỏi khi nó còn bé. Cô bé gạch số sáu mươi mốt đi và viết số hai. Hai thửa ruộng bằng nhau, cạnh $2$ mét, gộp lại được $4+4=8$ mét vuông. Một thửa cạnh $3$ mét có $9$ mét vuông. Thừa đúng một mét vuông, y như ý ông lão.

![Hình 1. Hai thửa nhỏ và một thửa lớn. Viên gạch màu cam là mét vuông thừa ra.](figs/01-vi.svg)

Oliver tìm được mấy đáp số tiếp theo trong lúc ăn hết một quả lê.

| Số thửa nhỏ | Cạnh mỗi thửa | Gộp lại | Thêm một | Cạnh thửa lớn |
|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 9 | 3 |
| 3 | 1 | 3 | 4 | 2 |
| 5 | 4 | 80 | 81 | 9 |
| 6 | 2 | 24 | 25 | 5 |
| 7 | 3 | 63 | 64 | 8 |

Chỉ cần ba chữ cái là cả bảng gọn vào một dòng. Gọi $d$ là số thửa nhỏ, $y$ là cạnh của mỗi thửa nhỏ, $x$ là cạnh của thửa lớn. Khi ấy

$$x^2-d\,y^2=1$$

Đây là **phương trình Pell**. Di chúc cho ta $d$, còn $x$ và $y$ thì ta phải tìm. Từ giờ ta viết mỗi đáp số thành một cặp, cạnh thửa lớn đứng trước, nên đáp số cho hai thửa là $(3;\ 2)$.

Có một đáp số mà với $d$ nào cũng đúng, và chẳng ai phải mất công tìm: $x=1$ và $y=0$, nghĩa là sáu mươi mốt thửa ruộng có cạnh bằng $0$ và một viên gạch lát. Đó là nghiệm **tầm thường**. Bà công chứng viên đọc lại cả hai câu di chúc rồi phán rằng ruộng rộng $0$ mét thì không phải là ruộng.

Người cháu thứ hai có lối thoát khác. Anh cho mỗi thửa nhỏ rộng một mét. Thửa lớn cần $62$ mét vuông, vậy cứ cho cạnh của nó là $\sqrt{62}$ mét, khoảng $7{,}87$, rồi anh xin chìa khóa nhà kho. Bà công chứng viên không nói gì. Bà đặt đầu chiếc ô lên mấy chữ "số mét nguyên". Cả câu đố nằm ở mấy chữ ấy. Bỏ chúng đi thì chỉ cần một chiếc máy tính bỏ túi. Có chúng thì đây là chuyện của các số nguyên, mà giữa hai số nguyên liền nhau là một khe hở, đáp số rất dễ rơi lọt xuống đó.

## Viên gạch không có chỗ ở

Người anh cả muốn tập trước với bốn thửa ruộng, vì anh thấy số bốn dễ thương hơn số sáu mươi mốt. Anh xếp bốn hình vuông bằng nhau thành hai hàng, mỗi hàng hai thửa, và chúng tự khép lại thành một hình vuông lớn, không hở chỗ nào. Giờ chỉ còn thêm một viên gạch nữa thôi. Anh vác viên gạch lên lưng, đi vòng quanh hình vuông tìm chỗ đặt.

Đến trưa anh vẫn còn đi.

![Hình 2. Bốn thửa cạnh 3 mét ghép thành hình vuông 6 nhân 6. Muốn có hình vuông kế tiếp phải thêm cả một đường viền 13 viên gạch.](figs/02-vi.svg)

Hình vuông không lớn lên bằng một viên gạch. Nếu cạnh là $s$ thì hình vuông kế tiếp có cạnh $s+1$, và đường viền ở giữa gồm $s$ viên một bên, $s$ viên bên kia, thêm một viên ở góc, tất cả là $2s+1$. Với cạnh $6$ thì cần $13$ viên. Chỉ hình vuông có cạnh $0$ mới bằng lòng với một viên duy nhất. Vì thế không có hai số chính phương nào hơn kém nhau $1$, trừ $0$ và $1$.

Vậy là xong chuyện bốn thửa ruộng, và không chỉ bốn. Nếu chính $d$ là một số chính phương, chẳng hạn $d=c^2$, thì các thửa nhỏ bao giờ cũng ghép được thành một hình vuông cạnh $c\,y$. Cho nên với $4$, $9$, $16$ và cả họ nhà chúng, chỉ có nghiệm tầm thường. Phương trình Pell chỉ đáng tìm khi **$d$ không phải là số chính phương**. Số sáu mươi mốt đạt yêu cầu, vì nó nằm giữa $49$ và $64$.

::: {.verse}
**Viên gạch thừa**

| Bốn thửa ruộng vuông vức
| Ghép lại khít như in.
| Còn viên gạch trên lưng,
| Anh đi vòng quanh tìm.
|
| Gạch rằng: "Bên cổng nhỏ
| Tôi đứng chẳng thành hàng.
| Mười ba viên một dãy
| Thì viền mới thẳng ngang."
|
| Anh đi từ sáng sớm
| Đến lúc bóng tròn chân.
| Hình vuông không lớn thêm,
| Chỉ cỏ mòn dần dần.
:::

## Phần lệch nhỏ nhất

Sao lại có người muốn thừa ra một mét vuông? Oliver cho rằng ông lão viết nhầm, thật ra ông muốn sáu mươi mốt thửa ghép lại vừa khít thành một hình vuông. Thế là hai bạn thử tìm một thửa vừa khít trước.

Không bao giờ có, và lý do nằm ở các số nguyên tố. Lấy một số chính phương, chẳng hạn $36=2\cdot2\cdot3\cdot3$, rồi tách ra thành các số nguyên tố. Số nguyên tố nào cũng có mặt một số chẵn lần, vì cạnh của hình vuông được nhân với chính nó nên mang mỗi thừa số đến hai lượt. Trong $61\,y^2$, phần $y^2$ mang đến một số chẵn lần số $61$, còn số $61$ đứng trước góp thêm một lần nữa. Thành ra số lần là số lẻ. Vì thế $61\,y^2$ không bao giờ là số chính phương, dù $y$ là bao nhiêu. Với $d$ nào không phải số chính phương thì cũng vậy, vì khi ấy trong $d$ có một số nguyên tố đứng một số lẻ lần.

Ta gọi số $x^2-d\,y^2$ là **độ lệch** của cặp $(x;\ y)$. Khi $d$ không phải số chính phương, độ lệch là một số nguyên và không bao giờ bằng $0$. Vậy thì gần nhất chỉ có thể là thừa $1$ hoặc thiếu $1$. Ông lão không hề nhầm. Ông đã đòi độ khớp tốt nhất mà các số nguyên cho phép, ở phía hơi thừa một chút.

Độ khớp ấy có việc để làm. Nếu $x^2$ gần bằng $d\,y^2$ thì $x/y$ gần bằng $\sqrt d$. Với hai thửa ruộng, ta được những phân số gần bằng $\sqrt2=1{,}414214$. Ngoài đáp số đầu, Alice còn tìm được hai đáp số lớn hơn:

| Đáp số khi $d=2$ | Phân số | Viết thập phân | Lớn hơn căn |
|---|---|---:|---:|
| $(3;\ 2)$ | 3/2 | 1,500000 | 0,085786 |
| $(17;\ 12)$ | 17/12 | 1,416667 | 0,002453 |
| $(99;\ 70)$ | 99/70 | 1,414286 | 0,000072 |

Sai bao nhiêu cũng tính ra được. Vế trái của phương trình là hiệu của hai bình phương, nên tách được thành $(x-y\sqrt d)(x+y\sqrt d)=1$. Chia cho $y$ và cho dấu ngoặc thứ hai:

$$\frac xy-\sqrt d=\frac1{y\,(x+y\sqrt d)}$$

Khi $x$ và $y$ lớn, vế phải rất bé. Một bác thợ mộc cần đường chéo mà không có máy tính thì cứ dùng $99/70$ là đủ cho cả đời. Mỗi nghiệm của phương trình Pell là một phân số nằm sát căn, sát hơn hẳn phần lớn các phân số cùng cỡ.

![Hình 3. Mỗi điểm lưới là một cặp số. Trên đường xiên thì độ lệch bằng 0, và không có điểm lưới nào nằm ở đó ngoài điểm góc. Các điểm xanh có độ lệch 1, các điểm xám có độ lệch −1.](figs/03-vi.svg)

## Bốn mươi lần thử với số sáu mươi mốt

Giờ đến bản di chúc thật. Không cần đoán hai số cùng lúc. Cứ chọn $y$, tính $61\,y^2$, rồi tìm số chính phương gần đó nhất. Nếu độ lệch bằng $1$ thì trang trại là của bạn.

| Cạnh $y$ | 61 thửa gộp lại | Số chính phương gần nhất | Độ lệch |
|---:|---:|---:|---:|
| 1 | 61 | 64 | +3 |
| 2 | 244 | 256 | +12 |
| 3 | 549 | 529 | −20 |
| 4 | 976 | 961 | −15 |
| 5 | 1525 | 1521 | −4 |

Ba người cháu đọc to các số chính phương, Alice ghi, còn Oliver đi tìm quy luật. Đến bữa trưa họ đã tới $y=40$.

![Hình 4. Độ lệch của số 61 khi cạnh chạy từ 1 đến 40, chỉ vẽ những độ lệch từ −20 đến 20. Các cạnh còn lại lệch nhiều hơn. Đường màu cam là chỗ của độ lệch 1, và không có điểm nào nằm trên đó.](figs/04-vi.svg)

Các độ lệch nhảy lung tung như đậu trên mặt trống. Có ba lần chúng đến gần. Cạnh $1$ lệch $3$, cạnh $5$ lệch $-4$, cạnh $21$ lệch $-5$. Đường màu cam vẫn trống. Đến chiều họ đã thử một nghìn cạnh mà đường ấy vẫn trống. Như thế có phải là không có thửa ruộng nào không? Không phải. Một nghìn lần thử trượt chẳng nói được gì về lần kế tiếp. Nếu có đáp số thì đáp số còn ở xa hơn. Nếu không có thì ta phải đưa ra một lý do, chứ không phải một danh sách.

## Đừng hỏi hàng xóm

Oliver chán con đường ấy rồi. Cậu nhìn sang hai số đứng cạnh sáu mươi mốt, và cả hai đầu hàng ngay. Với sáu mươi thửa, đáp số là $(31;\ 4)$, vì $961=960+1$. Với sáu mươi hai thửa, đáp số là $(63;\ 8)$, vì $3969=3968+1$. Số sáu mươi mốt nằm chính giữa, cậu bảo, vậy đáp số của nó cũng phải nằm chính giữa, khoảng $(47;\ 6)$. Cậu đem phần lê của mình ra cược.

Ý ấy không dở, nhưng cậu mất sạch lê. Bình phương của $47$ là $2209$, còn sáu mươi mốt thửa cạnh $6$ gộp lại được $2196$. Thừa tới mười ba mét vuông.

Alice vẽ đáp số nhỏ nhất của mấy số đầu tiên, để xem trong họ này hàng xóm cư xử với nhau ra sao.

![Hình 5. Cạnh y nhỏ nhất dùng được, với d từ 2 đến 15. Cột của số 13 phải cao tới 180, xuyên qua mép trên của trang giấy.](figs/05-vi.svg)

Mười hai chỉ cần $y=2$, mười bốn chỉ cần $y=4$. Đứng giữa là mười ba, và đáp số nhỏ nhất của nó là $(649;\ 180)$. Mới bước sang phải một bước mà đã vọt lên một trăm tám mươi. Vậy nhìn $d$ lớn hay nhỏ thì hầu như không biết được gì. Điều quyết định là $\sqrt d$ nằm ở đâu giữa các phân số, và $\sqrt{13}$ nằm ở một chỗ mà các phân số nhỏ không đến gần được.

Dưới gốc lê, không ai biết cột của số sáu mươi mốt cao bao nhiêu. Biết đâu nó không có ngọn. Có phải $d$ nào không là số chính phương thì cũng có đáp số không? Câu hỏi ấy nghiêm túc lắm, và hai truyện nữa ta sẽ thấy vì sao câu trả lời là có.

## Con đường đã đi

![Hình 6. Từ bản di chúc đến câu hỏi còn bỏ ngỏ.](figs/06-vi.svg)

Bà công chứng viên lên dây đồng hồ báo thức, vì sáng mai bà sẽ trở lại. Bản di chúc còn nằm trên ghế vắt sữa, và ai đó đã lấy phấn viết xuống phía dưới:

::: {.verse}
**Bản di chúc, đọc lần thứ ba**

| Nếu d là số chính phương,
| Thì xin về nghỉ, hết đường đi quanh.
| Nếu không, chẳng thể khít thành,
| Chỉ mong lệch một là lành lắm thay.
| Chia x cho y, thử ngay:
| Phân số nằm sát căn này chẳng xa.
| Chọn y, tính nhẩm trong nhà,
| Thêm vào một mét xem ra vuông không.
| Chớ sang hàng xóm mà trông:
| Mười hai cần hai là xong tức thì.
| Mười ba đứng sát, lạ kỳ,
| Một trăm tám chục, lê thì chào thua!
:::

Có một điều theo Alice về tận nhà. Với hai thửa ruộng, trong sổ cô có ba đáp số, $(3;\ 2)$, $(17;\ 12)$ và $(99;\ 70)$, mà cô chỉ đo mỗi cặp đầu tiên. Hai cặp kia tự hiện ra khi cô nghịch với nó. Chẳng lẽ một đáp số lại sinh được đáp số khác?

## Bí mật toán học

> **Phương trình Pell.** Cho $d$ là một số nguyên dương không phải số chính phương. Ta tìm các số nguyên $x$ và $y$ sao cho $x^2-d\,y^2=1$.
>
> Các nghiệm $(1;\ 0)$ và $(-1;\ 0)$ gọi là nghiệm **tầm thường**.
>
> **Nếu $d=c^2$ là số chính phương** thì phương trình chỉ có nghiệm tầm thường.
>
> **Nếu $x,y>0$ là một nghiệm** thì $0<\dfrac xy-\sqrt d=\dfrac1{y\,(x+y\sqrt d)}<\dfrac1{2\sqrt d\;y^2}$.

Cách đọc các ký hiệu: $d$ đã cho, còn $x$ và $y$ là ẩn. Chuỗi ở dòng cuối nói rằng phân số $x/y$ lớn hơn căn một chút, và phần hơn ấy nhỏ hơn $1$ chia cho $2\sqrt d\;y^2$. Bước cuối đúng vì $x$ lớn hơn $y\sqrt d$, nên $x+y\sqrt d$ lớn hơn $2y\sqrt d$. Trong phương trình, $x$ và $y$ cũng có thể âm, nhưng bình phương lên thì không còn dấu nữa, nên chỉ cần biết các nghiệm dương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương trình Pell | Một thửa lớn, $d$ thửa nhỏ, thừa một viên gạch | Tìm những hình vuông gần khít nhau |
| $d$ không được là số chính phương | Viên gạch bị vác đi quanh hình vuông | Biết khi nào không có gì để tìm |
| Độ lệch | Một số không bao giờ bằng 0 | Nói một cặp số gần đúng đến đâu |
| Phân số sát căn | Những điểm men theo đường xiên | Tính với $\sqrt d$ bằng số nguyên |
| Đáp số nhỏ nhất | Cột xuyên qua mép giấy | Đừng nhìn hàng xóm mà đoán $d$ |

## Thử nghĩ xem

1. Một ông chủ trại khác để lại mười sáu thửa ruộng bằng nhau và cùng một bản di chúc. Ba người cháu sẽ tìm được gì?
2. Với $99$ thửa ruộng thì chẳng ai phải đi tìm. Vì sao?
3. Oliver kéo mọi cạnh trong đáp số $(3;\ 2)$ dài gấp mười lần. $(30;\ 20)$ có còn là đáp số cho hai thửa ruộng không?

::: {.answers}
**Lời giải.** 1. Chỉ được nghiệm tầm thường. Mười sáu hình vuông bằng nhau ghép thành một hình vuông có cạnh gấp bốn, mà không số chính phương nào lớn hơn một số chính phương khác đúng $1$, trừ $1$ và $0$. 2. Vì $99$ là $100-1$. Lấy các thửa nhỏ cạnh $1$: gộp lại được $99$ mét vuông, thêm một nữa là $10^2$. Với mọi $d=c^2-1$, trong đó $c$ ít nhất bằng $2$, đáp số nhỏ nhất là $(c;\ 1)$. 3. Không. Độ lệch được tính bằng các bình phương nên lớn lên một trăm lần: $900-800=100$. Một mét vuông thì không lớn theo các cạnh. Bởi thế bản di chúc nói về số nguyên, không phải về hình dạng.
:::

## Ghi chú lịch sử

**Người chẳng liên quan gì.** John Pell là nhà toán học Anh sống ở thế kỷ 17, và phương trình mang tên ông là do nhầm lẫn. Leonhard Euler tưởng rằng một cách giải là của Pell, trong khi cách ấy do một người Anh khác tìm ra, William Brouncker. Nhà toán học Hendrik Lenstra viết rằng những cố gắng đổi tên phương trình "đều đã thất bại". Dù vậy, trong một cuốn sách đại số của Johann Rahn mà Pell có giúp viết, phương trình này có xuất hiện, nên có lẽ Euler cũng không nhầm hẳn. Cái tên cứ thế ở lại, như viên gạch chưa ai tìm được chỗ đặt.

*Nguồn: H. W. Lenstra, "Solving the Pell equation", trong Algorithmic Number Theory, MSRI Publications 44, 2008; MacTutor, "Pell's equation" và "John Pell".*

**Số sáu mươi mốt không phải tình cờ.** Năm 1657, Pierre de Fermat, sống ở miền nam nước Pháp, gửi lời thách đố tới các nhà toán học ở Anh và ở các nước khác. Một trong những ví dụ của ông chính là phương trình Pell với $61$. Ông viết rằng ông chờ lời giải, và nếu nước Anh cùng những miền khác của xứ Gaule không giải được thì xứ Gaule vùng Narbonne sẽ giải. Xứ Gaule vùng Narbonne chính là quê ông. Nếu là số $60$, đáp số $(31;\ 4)$ đã nằm trên bàn trước bữa trưa. Ông lại chọn số bên cạnh.

*Nguồn: MacTutor, "Pell's equation".*
