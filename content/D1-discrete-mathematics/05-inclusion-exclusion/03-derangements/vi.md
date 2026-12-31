---
title: Không lá nào đúng chỗ
form: 2
quote: "Thư nào cũng đã nằm trong phong bì. Còn đúng phong bì hay không thì mời hỏi phòng khác."
by: "Bác phân thư ca đêm, khi đèn sáng trở lại"
---

Bỏ mười lá thư vào mười phong bì trong bóng tối thì chẳng khó. Chỉ khó ở chỗ bỏ cho đúng phong bì.

Khi đèn sáng trở lại, mười chiếc phong bì nằm trên bàn, chiếc nào cũng đã có thư và đã dán ngay ngắn. Bác phân thư ca đêm là người gọn gàng, bỏ xong lá nào bác dán luôn lá ấy. Mà quy định của bưu điện ghi rằng thư đã dán thì chỉ người có tên trên phong bì mới được mở. Thế là bác ngồi trước mười lá thư, bên ngoài thì thuộc lòng, còn bên trong thì chịu.

"Thế nào cũng có ít nhất một lá đúng chứ nhỉ?" bác hỏi khi Alice và Oliver tới. "Tình cờ thôi, nhưng cũng là đúng."

Oliver tin chắc như vậy. Lá nào cũng có cơ may của mình, mà ở đây có tới mười lá. Nếu là mười nghìn lá thì cậu còn tin hơn nữa, vì đông như thế kiểu gì chẳng có lá rơi đúng chỗ.

Alice thì không chắc. Có mười phong bì, nên mỗi lá chỉ có một phần mười cơ may gặp đúng phong bì của mình. Với mười nghìn lá thì cơ may ấy là một phần mười nghìn, gần như chẳng có gì. Càng đông thư, từng lá càng ít hy vọng.

![Hình 1. Mười lá thư, mười phong bì đã dán, và một ngọn đèn sáng lại quá muộn.](figs/01-vi.svg)

Nghe ai nói cũng có lý, mà hai người không thể cùng đúng. Bạn hãy tự đoán trước khi đọc tiếp. Chuyện không lá nào nằm đúng phong bì dễ xảy ra hơn với mười lá, hay với mười nghìn lá?

## Hai lá, ba lá, bốn lá

Trước hết phải biết mình đang đếm cái gì. Bác phân thư chẳng nhìn thấy gì, nên không cách xếp nào được ưu ái hơn cách nào. Mọi cách bỏ thư vào phong bì có khả năng xảy ra như nhau. Lá đầu tiên vào được bất kỳ chiếc nào trong mười phong bì, lá sau vào một trong chín chiếc còn lại, cứ thế mãi, nên có tất cả $10!=3\,628\,800$ cách. Câu hỏi là trong đó có bao nhiêu cách mà mọi lá đều sai chỗ, và số ấy chiếm bao nhiêu phần của tất cả các cách.

Mỗi cách bỏ thư vào phong bì là một thứ tự, hay một **hoán vị**, của các số từ $1$ đến $10$. Lá thư nằm đúng phong bì của mình gọi là một **điểm bất động**. Ta sẽ đếm các **hoán vị không có điểm bất động**, và viết $D_n$ cho số hoán vị như thế của $n$ thứ.

Một lá thư thì luôn đúng chỗ, nên $D_1=0$. Hai lá thì hoặc cả hai cùng đúng, hoặc đã đổi chỗ cho nhau, nên $D_2=1$, tức là một nửa số cách. Với ba lá, trong sáu cách có hai cách sai hết.

![Hình 2. Tất cả các cách với hai lá và với ba lá thư. Ô là phong bì, số trong ô là lá thư. Lá nào nằm đúng phong bì của mình thì có màu cam.](figs/02-vi.svg)

Với bốn lá thư, Alice vẽ đủ $24$ cách. Cô vẽ cẩn thận, vì đã vẽ ra thì đếm được.

![Hình 3. 24 cách với bốn lá thư. Ở chín cách có khung xanh, không lá nào đúng chỗ.](figs/03-vi.svg)

| Số thư | Tất cả các cách | Sai hết | Tỉ lệ |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 2 | 1 | 0,5 |
| 3 | 6 | 2 | 0,3333 |
| 4 | 24 | 9 | 0,3750 |

Oliver tưởng tỉ lệ sẽ giảm dần, Alice thì tưởng tỉ lệ sẽ tăng dần. Hóa ra tỉ lệ ấy cứ một lên một xuống.

## Riêng tối nay, đúng chỗ là lỗi

Với mười lá thư thì không ai vẽ nổi hết các cách. Nhưng ở mục 5.2 ta đã học cách đếm những thứ không có lỗi nào, còn ở đây ta cần những cách không có lá nào đúng chỗ. Vậy riêng tối nay phải lật ngược mọi sự: lá thư nằm đúng phong bì là một lỗi. Bác phân thư xin chúng ta nói nhỏ câu này.

Bốn lá thư cho bốn lỗi có thể xảy ra: lá $1$ đúng chỗ, lá $2$ đúng chỗ, và cứ thế. Có bao nhiêu cách mang ít nhất lỗi "lá $1$ đúng chỗ"? Lá $1$ đã yên vị, ba lá kia nằm thế nào cũng được, nên có $3!=6$ cách. Nếu hai lá chọn trước đều đúng chỗ, hai lá còn lại có $2!=2$ cách, và có $6$ kiểu chọn hai lá. Nếu ba lá chọn trước đều đúng chỗ, lá cuối có $1!=1$ cách, và có $4$ kiểu chọn. Cả bốn lá cùng đúng thì có một cách. Vậy quy tắc cho

$$24-4\cdot6+6\cdot2-4\cdot1+1=24-24+12-4+1=9$$

và đó chính là chín cách trong Hình 3.

Bây giờ đến $n$ lá thư. Ta chọn $j$ lá cho nằm đúng chỗ, $n-j$ lá còn lại có $(n-j)!$ cách. Ở Chương 2 ta đã đếm số cách chọn $j$ thứ từ $n$ thứ: có $\dfrac{n!}{j!\,(n-j)!}$ cách. Đó chính là số mà Chương 3 viết là $\binom nj$. Nhân hai số ấy với nhau thì $(n-j)!$ triệt tiêu, chỉ còn lại một thứ rất gọn:

$$S_j=\frac{n!}{j!\,(n-j)!}\cdot(n-j)!=\frac{n!}{j!}$$

Phần nào của tổng cũng có $n!$, nên ta đưa $n!$ ra ngoài:

$$D_n=n!\left(1-\frac1{1!}+\frac1{2!}-\frac1{3!}+\cdots+(-1)^n\frac1{n!}\right)$$

Tất cả có $n!$ cách. Vậy phần trong ngoặc chính là tỉ lệ những cách không có lá nào đúng chỗ.

## Số lá thư biến đi đâu

Ta nhìn vào trong ngoặc. Đầu tiên là $1-1+\frac12-\frac16+\frac1{24}$, và đầu tiên luôn là như thế, dù có bốn lá thư, mười lá hay mười nghìn lá. Số lá thư không làm thay đổi các phần. Số ấy chỉ cho biết tổng dừng ở đâu.

![Hình 4. Tỉ lệ lên rồi xuống, nhưng bước sau luôn nhỏ hơn bước trước. Từ bảy lá thư trở đi, tỉ lệ hầu như đứng yên.](figs/04-vi.svg)

Mà các bước thì teo đi rất nhanh. Phần dành cho lá thứ năm là $\frac1{120}$, phần dành cho lá thứ sáu chỉ còn $\frac1{720}$.

Các bước cứ một lên một xuống, và bước sau nhỏ hơn bước trước. Vì thế tỉ lệ bị nhốt giữa hai chỗ vừa đi qua. Với hai lá thư, tỉ lệ là $0{,}5$, với ba lá là $0{,}3333$. Bước kế tiếp đi lên, nhưng lên ít hơn lần vừa xuống, nên không về lại tới $0{,}5$ mà dừng ở $0{,}3750$. Rồi một bước đi xuống, nhưng xuống ít hơn lần vừa lên, nên không về lại tới $0{,}3333$. Từ đây trở đi, mọi tỉ lệ đều nằm giữa $0{,}3333$ và $0{,}3750$, rồi giữa $0{,}3667$ và $0{,}3750$, và cứ thêm một lá thư thì khoảng ấy lại hẹp thêm.

Sau mười lá thư, bước kế tiếp sẽ là $\frac1{11!}$, tức là một phần của $39\,916\,800$ phần. Vậy tỉ lệ với mười nghìn lá chênh với tỉ lệ của mười lá chưa tới chừng ấy.

| Số thư | Sai hết | Tỉ lệ |
|---:|---:|---:|
| 5 | 44 | 0,3667 |
| 6 | 265 | 0,3681 |
| 7 | 1854 | 0,3679 |
| 10 | 1 334 961 | 0,3679 |
| 10 000 | một số có hơn 35 000 chữ số | 0,3679 |

Hóa ra cả hai đều đoán trật. Với mười nghìn lá, chuyện mọi lá đều sai chỗ không khó xảy ra hơn như Oliver nghĩ, cũng không dễ xảy ra hơn như Alice nghĩ. Cả hai trường hợp, tỉ lệ đều nhỉnh hơn một phần ba một chút, và giống nhau đến bảy chữ số sau dấu phẩy. Lý do của Oliver là thật, vì thư nhiều hơn. Lý do của Alice cũng là thật, vì mỗi lá ít hy vọng hơn. Phép tính cho thấy hai lý do ấy cộng lại thì ra sao: tỉ lệ hầu như không nhúc nhích.

::: {.verse}
**Lá thư gửi nhầm**

| Tôi là thư gửi cho dì,
| Đèn vừa phụt tắt, lạc đi nhà người.
| Dì cầm thư "Cổng gãy rồi",
| Người lo sửa cổng được mời cơm chiều.
| Cả mười lá lạc đủ điều,
| Không ai đúng cửa, thật liều, đèn ơi!
| Bác phân thư ngẫm mà cười:
| "Ba đêm, một bận cả mười lạc đi.
| Nhỉnh hơn một chút, nhớ ghi!
| Nhờ ông thợ điện tức thì sửa đèn!"
:::

## Con số đứng đằng sau

Nếu số thư cứ tăng mãi thì tỉ lệ đi về đâu? Nếu tổng trong ngoặc được viết tiếp mãi mãi, giá trị của tổng là $\dfrac1e$, khoảng $0{,}36787944$. Ở đây $e$ là một con số riêng, khoảng $2{,}71828$. Vì sao tổng kéo dài mãi ấy cho đúng $\frac1e$ thì truyện này không chứng minh. Ta chỉ mượn kết quả từ Chương 16 của tập N1, nơi giải thích số $e$.

Tỉ lệ với mười lá thư là $0{,}36787946$. Số ấy không phải $\frac1e$, chỉ là hàng xóm sát vách. Và dù bao nhiêu lá thư đi nữa, tỉ lệ cũng không bao giờ trúng $\frac1e$. Tỉ lệ là phân số của hai số nguyên, $D_n$ chia cho $n!$, còn $e$ thì không viết được thành phân số như vậy. Điều này ta cũng mượn từ Chương 16 của N1. Thế thì $\frac1e$ cũng không viết được.

![Hình 5. Những chữ số khớp với một phần e được tô màu. Từ năm lá đến mười lá, số chữ số khớp tăng từ hai lên bảy, vậy mà chẳng bao giờ khớp hết.](figs/05-vi.svg)

Trong ngoặc còn giấu một điều nữa. Khi đi từ chín lá lên mười lá, các phần trong ngoặc giữ nguyên, ở cuối có thêm một phần mới. Bên ngoài ngoặc, $9!$ thành $10!$, tức là $10\cdot9!$. Vậy mọi thứ đã có đều được nhân với $10$, còn phần mới góp thêm $10!\cdot\frac1{10!}=1$. Vậy $D_{10}=10\cdot D_9+1$, và từ $D_9=133\,496$ ta có ngay $1\,334\,961$ chỉ trong một dòng. Tổng quát:

$$D_n=n\cdot D_{n-1}+(-1)^n$$

## Chỉ sai đúng một lá

"Vậy có khi chỉ sai một lá thôi," bác phân thư nói, cố tìm chỗ bấu víu.

Đó lại là chuyện duy nhất không bao giờ xảy ra. Nếu chín lá đã nằm đúng phong bì thì lá thứ mười chỉ còn một phong bì để vào, và đó chính là phong bì của lá ấy. Alice đếm lại $24$ hình vẽ, lần này theo số lá đúng chỗ. Muốn có đúng $k$ lá đúng chỗ, ta chọn $k$ lá ấy, còn mọi lá khác phải sai hết.

| Số lá đúng trong bốn lá | Số cách | Đếm thế nào |
|---:|---:|---|
| 0 | 9 | $D_4$ |
| 1 | 8 | 4 kiểu chọn, phần còn lại $D_3=2$ |
| 2 | 6 | 6 kiểu chọn, phần còn lại $D_2=1$ |
| 3 | 0 | 4 kiểu chọn, phần còn lại $D_1=0$ |
| 4 | 1 | tất cả đều đúng |

![Hình 6. 24 cách xếp theo số lá thư đúng chỗ. Có một khoảng trống ở số ba.](figs/06-vi.svg)

Rồi họ uống trà dưới ánh đèn. Uống cạn mới biết Oliver vừa uống tách của Alice, Alice uống tách của bác phân thư, còn bác phân thư uống tách của Oliver. Euclid thì chiếm bình sữa, mà bình sữa cũng đâu phải phần của chú mèo.

Sáng hôm sau, mười lá thư lên đường. Tối đến, có người gõ cửa phòng phân thư. Ba mươi năm nay chưa từng có chuyện ấy. Bên ngoài là một bà cầm lá thư nói về cái cổng gãy, sau lưng bà là một ông cầm thiếp mời ăn tối, sau lưng ông là tám người nữa, ai cũng nghiêng ngó phong bì của nhau mà cười. Thế là đủ mười người. Người thứ mười một là cô hàng xóm của bà có cái cổng. Cô không có lá thư nào, chỉ đi theo để xem thư của mọi người. Bác phân thư đếm hai lần, rồi đi đun nước.

## Con đường đã đi

![Hình 7. Từ chiếc bàn trong bóng tối đến con số đứng đằng sau.](figs/07-vi.svg)

Khách về hết rồi, ngọn đèn vẫn còn ngẫm nghĩ:

::: {.verse}
**Ngọn đèn làm tính**

| Một trừ đi một, số không,
| Cộng vào một nửa là trông thấy nhiều.
| Bớt phần sáu, sụt bấy nhiêu,
| Phần hai mươi bốn, thêm liều tí teo.
| Bước sau lại bé hơn theo,
| Lên lên xuống xuống, chẳng trèo đi đâu.
| Dù mười, dù vạn, như nhau:
| Hơn phần ba chút, trước sau thế thôi.
:::

Cô hàng xóm lúc nãy bảo rằng cô thèm được nhận thư lắm, gửi nhầm cũng được, vì chẳng ai viết cho cô bao giờ. Bác phân thư nghĩ mãi về câu ấy. Trên giá vẫn còn bảy lá thư bị nước cuốn mất địa chỉ. Nếu đem tặng cho những người chưa từng có thư, thì có bao nhiêu cách chia để không ai phải ra về tay không?

## Bí mật toán học

> **Hoán vị** của $n$ thứ là một trong $n!$ thứ tự của chúng. **Điểm bất động** là một thứ nằm đúng chỗ của mình. Gọi $D_n$ là số **hoán vị không có điểm bất động** của $n$ thứ.
>
> **Công thức:** $D_n=n!\left(1-\dfrac1{1!}+\dfrac1{2!}-\cdots+(-1)^n\dfrac1{n!}\right)$.
>
> **Từ $n-1$ lên $n$:** $D_n=n\cdot D_{n-1}+(-1)^n$.
>
> **Tỉ lệ:** nếu $n!$ thứ tự có khả năng như nhau thì xác suất để không có điểm bất động nào là $\dfrac{D_n}{n!}$. Số này chênh với $\dfrac1e\approx0{,}3679$ một khoảng nhỏ hơn $\dfrac1{(n+1)!}$, và không bao giờ bằng $\dfrac1e$.
>
> **Đúng $k$ điểm bất động:** chọn $k$ thứ nằm đúng chỗ, rồi nhân với $D_{n-k}$. Ở đây $D_0=1$.

Cách đọc các ký hiệu: $n!$ là $1\cdot2\cdot3\cdots n$. Thừa số $(-1)^n$ bằng $1$ khi $n$ chẵn và bằng $-1$ khi $n$ lẻ. Xác suất là tỉ lệ trong tất cả các cách, khi mọi cách có khả năng như nhau. Ta quy ước $D_0=1$ vì khi không có lá thư nào thì có một cách, là chẳng làm gì cả, và khi ấy không có lá nào nằm đúng phong bì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đặt tên cho lỗi | Riêng tối nay, lá thư đúng chỗ là lỗi | Dùng được quy tắc của mục 5.2 |
| Hoán vị không có điểm bất động | Chín khung xanh trong 24 cách | Đếm các thứ tự sai hết |
| Các bước nhỏ dần | Tỉ lệ gần như đứng yên sau bảy lá | Thấy vì sao mười lá và mười nghìn lá giống nhau |
| Sát bên $\frac1e$ | Chữ số khớp dần mà không bao giờ khớp hết | Ước lượng ngay |
| Không thể chỉ sai một lá | Khoảng trống ở số ba | Bắt lỗi một lời đoán |

## Thử nghĩ xem

1. Năm lá thư được bỏ vào phong bì trong bóng tối. Có bao nhiêu cách mà chỉ một lá đúng chỗ? Số này có nhiều hơn số cách không lá nào đúng chỗ không?
2. Dùng máy tính bỏ túi tính $5!/e$. Số nguyên gần nhất là bao nhiêu? Vì sao số ấy phải là $D_5$?
3. Nếu bác phân thư sờ thấy một phong bì dày hơn hẳn những chiếc khác thì đáp số có còn là $0{,}3679$ không?

::: {.answers}
**Lời giải.** 1. Có $5$ kiểu chọn lá đúng chỗ và $D_4=9$ cách cho bốn lá kia, vậy có $45$ cách. Không lá nào đúng chỗ thì có $D_5=5\cdot9-1=44$ cách. Vậy số cách mà chỉ một lá đúng chỗ nhiều hơn, nhưng chỉ hơn một cách. 2. $5!/e$ xấp xỉ $44{,}15$, số nguyên gần nhất là $44=D_5$. Tỉ lệ chênh với $1/e$ chưa đến $1/6!$. Nhân với $5!$ thì mức chênh chưa đến $1/6$, tức là chưa đến một nửa. 3. Không chắc nữa. Ta đã đếm với điều kiện mọi cách có khả năng như nhau, vì bác không biết gì cả. Nếu sờ thấy lá nào dài, phong bì nào dày, thì vài cách sẽ dễ xảy ra hơn những cách khác, và phải đếm kiểu khác.
:::

## Ghi chú lịch sử

**Trò chơi mười ba.** Năm 1708, Pierre Rémond de Montmort cho in một cuốn sách về các trò may rủi. Trong đó có trò Treize, tiếng Pháp nghĩa là mười ba. Người chia bài lật mười ba quân bài, miệng gọi "một", "hai", "ba" cho đến "mười ba", và thắng nếu có lúc lật trúng quân bài mình đang gọi. Luật đầy đủ, với ván mới sau mỗi lần thắng, rối đến mức năm 1710 Jean Bernoulli viết cho Montmort rằng cả đời người cũng không đủ để tính cho xong. Thời nay thì máy tính đã tính xong. Montmort bắt đầu từ những câu hỏi đơn giản hơn, và câu đầu tiên chính là câu hỏi về mười lá thư của chúng ta.

*Nguồn: P. G. Doyle và C. M. Grinstead, "Solution of Montmort's Problème du Treize", 2010.*

**Cỗ máy không thể viết A thành A.** Trong Thế chiến thứ hai, điện tín của quân Đức được xáo trộn bằng một cỗ máy tên là Enigma. Bấm một phím thì một chữ cái khác sáng lên. Do cách dòng điện chạy vào rồi chạy ngược ra trong máy, chữ sáng lên không bao giờ là chữ trên phím vừa bấm. Tony Sale, người viết về cỗ máy này và về những người đã giải được điện tín của quân Đức, gọi đó là "một sai lầm thiết kế rất nghiêm trọng". Dù máy được chỉnh thế nào, bảng chữ cái đi ra luôn là một hoán vị không có điểm bất động của bảng chữ cái đi vào.

*Nguồn: T. Sale, "The components of the Enigma machine", codesandciphers.org.uk.*
