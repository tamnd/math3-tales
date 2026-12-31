---
title: Tấm thẻ nào đây?
form: 2
quote: "Hôm nọ họ mua của tôi sáu cái móc, hôm nay lại mua sáu cái đinh ghim. Chẳng biết trong ấy họ làm gì."
by: "Ông chủ hàng đồ sắt"
---

Oliver có hẳn một phương pháp. Cậu trút cả giỏ thư ra chiếc bàn dài của nhà rút thăm, tất cả bốn mươi mốt bức, rồi xếp theo thứ được nhắc đến trong thư. Thư nói về lá thăm thì để bên trái, vì cậu nghĩ hễ rút thăm thì là nhị thức. Thư nói về nho khô hay sao băng thì để bên phải, vì nho khô là Poisson. Ai đang đợi điều gì thì được vào giữa. Hai mươi phút sau, trên bàn có ba chồng ngay ngắn, và cậu đem việc rửa bát ra cược cho ba chồng ấy.

Trong lúc đó Alice đã ghim lên tường sáu tấm thẻ, mỗi tấm cho một phân phối của mấy tuần qua. Trên mỗi tấm, cô vẽ một ví dụ với những con số nhỏ.

![Hình 1. Sáu tấm thẻ trên tường. Phần lớn các hình nhỏ lấy từ chén trà.](figs/01-vi.svg)

Bà thư ký giữ bình đi dọc chiếc bàn một lượt. Bà không cãi ai cả. Bà chỉ rút từ chồng bên trái ra năm bức thư và đặt cạnh nhau.

## Một chiếc bình, năm câu hỏi

| Phố Đèn Lồng hỏi | Đáp số có thể là | Tấm thẻ |
|---|---|---|
| Ngày mai vương miện có về phố không? | 0 hoặc 1 | $\operatorname{Ber}(\frac1{50})$ |
| Trong 30 buổi sáng, phố được mấy vương miện? | từ 0 đến 30 | $\operatorname{Bin}(30,\frac1{50})$ |
| Sáng thứ mấy thì phố được vương miện đầu tiên? | 1, 2, 3 và cứ thế | $\operatorname{Geom}(\frac1{50})$ |
| Còn vương miện thứ ba thì sáng thứ mấy? | 3, 4, 5 và cứ thế | $\operatorname{NegBin}(3,\frac1{50})$ |
| Trong bảy người khiêng kiệu có mấy người của phố? | từ 0 đến 7 | $\operatorname{Hyp}(500,10,7)$ |

Cả năm bức đều nói về mười lá thăm ấy trong chiếc bình ấy, vậy mà cần đến năm tấm thẻ khác nhau. (Tấm thứ nhất mới có trên tường, chứ trong chương thì không mới. Phân phối của một phép thử Bernoulli, ghi 1 khi thành công và 0 khi thất bại, được viết là $\operatorname{Ber}(p)$.)

Chồng bên phải cũng chẳng khá hơn. Trên cùng là bức thư này: "Bát của tôi có 6 quả nho khô và 4 hạt dẻ. Tôi nhắm mắt lấy ba thứ. Tôi được mấy quả nho?" Đó là một nắm lấy ra mà không trả lại gì, y như bảy người khiêng kiệu. Tấm thẻ của bức thư này là $\operatorname{Hyp}(10,6,3)$ chứ không phải Poisson.

Chiếc bình không quyết định, quả nho cũng không. Điều quyết định là ta rút thế nào và đếm cái gì: có những phép thử nào, xác suất của chúng ra sao, và chúng có ảnh hưởng đến nhau không. Bản mô tả ấy gọi là **mô hình**. Phân phối gắn với mô hình, chứ không gắn với đồ vật. Oliver trút cả ba chồng trở lại vào giỏ.

## Trên thẻ ghi những gì

Trước khi xếp lại, Alice viết nốt các tấm thẻ. Trên mỗi tấm, cô ghi câu hỏi mà tấm thẻ ấy trả lời, cùng hai con số ta đã biết trong chương này.

| Tấm thẻ | Câu hỏi | Trung bình | Phương sai |
|---|---|---:|---:|
| $\operatorname{Ber}(p)$ | Lần này có thành công không? | $p$ | $p(1-p)$ |
| $\operatorname{Bin}(n,p)$ | Trong $n$ phép thử có mấy lần thành công? | $np$ | $np(1-p)$ |
| $\operatorname{Geom}(p)$ | Lần thành công đầu tiên rơi vào phép thử thứ mấy? | $\frac1p$ | $\frac{1-p}{p^2}$ |
| $\operatorname{NegBin}(r,p)$ | Lần thành công thứ $r$ rơi vào phép thử thứ mấy? | $\frac rp$ | $\frac{r(1-p)}{p^2}$ |
| $\operatorname{Hyp}(N,K,n)$ | Trong nắm $n$ lá lấy từ $N$ lá có mấy lá thuộc $K$ lá được đánh dấu? | $n\frac KN$ | $n\frac KN(1-\frac KN)\frac{N-n}{N-1}$ |
| $\operatorname{Poisson}(\lambda)$ | Trong một quãng thời gian hay một khoảng không gian có mấy điều hiếm xảy ra, nếu trung bình là $\lambda$? | $\lambda$ | $\lambda$ |

Chỉ có phương sai ở dòng thứ tư là mới. Muốn có lần thành công thứ $r$ thì phải qua $r$ quãng đợi. Chiếc bình không nhớ gì, nên các quãng đợi ấy độc lập, và phương sai của chúng cộng lại với nhau.

## Ba câu hỏi

Giờ thì bức thư nào cũng bị hỏi đúng ba câu, theo thứ tự này.

**Cái gì đã định trước?** Có khi chỗ dừng đã định trước: mười lần gieo, một nắm thăm, một buổi tối. Khi ấy ta đếm số lần thành công cho đến chỗ dừng. Có khi số lần thành công đã định trước, và ta đếm số phép thử cho đến khi đủ. Đừng tin vào chữ trong thư. "Phải gieo bao nhiêu lần mới được mặt sáu đầu tiên?" cũng hỏi "bao nhiêu", vậy mà đó là một quãng đợi.

![Hình 2. Cùng một dải buổi sáng, một lần đọc đến một buổi đã định, hai lần đọc đến một vương miện đã định.](figs/02-vi.svg)

**Ta có biết có bao nhiêu phép thử không?** Mười lần gieo thì biết. Nhưng chẳng ai nói được tối nay có bao nhiêu ngôi sao có thể băng. Nếu có rất nhiều phép thử, phép thử nào cũng có xác suất nhỏ xíu, và ta chỉ biết trung bình, thì ta nhìn sang tấm thẻ Poisson. (Bức thư nào hỏi về một quãng đợi thì không có số phép thử định trước, nên bỏ qua câu hỏi này.)

**Các phép thử có độc lập với nhau và cùng một xác suất không?** Câu này đòi hai điều. Xác suất không được đổi từ phép thử này sang phép thử khác, và không phép thử nào được ảnh hưởng đến phép thử khác. Nếu lá thăm được thả lại và bình được khuấy thì cả hai điều đều đúng. Lấy cả nắm một lúc thì mỗi lá làm thay đổi xác suất của lá sau, và ta nhìn sang tấm thẻ siêu bội. Nếu các phép thử ảnh hưởng đến nhau theo cách khác thì có thể chẳng có tấm thẻ nào. Ít khi chỉ đọc thư mà trả lời được câu này. Ta phải giả thiết một điều gì đó, và nên nói rõ là mình giả thiết.

![Hình 3. Đường đi của một bức thư qua ba câu hỏi. Câu hỏi cuối là chung cho mọi bức thư, và có một lối ra không có thẻ.](figs/03-vi.svg)

| Bức thư | Cái đã định trước | Tấm thẻ | Trung bình |
|---|---|---|---:|
| Tôi gieo xúc xắc mười lần. Được mấy mặt sáu? | 10 lần gieo | $\operatorname{Bin}(10,\frac16)$ | 1,67 |
| Mỗi lần quăng câu, tôi được cá với xác suất $\frac18$. Bao lâu mới có con đầu tiên? | 1 con cá | $\operatorname{Geom}(\frac18)$ | 8 |
| Tôi cần ba mặt sáu. Gieo đến lần thứ mấy thì đủ? | 3 mặt sáu | $\operatorname{NegBin}(3,\frac16)$ | 18 |
| Tôi lấy ba thứ từ chiếc bát có nho khô và hạt dẻ. | 3 thứ cùng lúc | $\operatorname{Hyp}(10,6,3)$ | 1,8 |
| Mỗi tối trung bình có bốn con bướm đêm đến bên đèn nhà tôi. Tối nay được mấy con? | một buổi tối | $\operatorname{Poisson}(4)$ | 4 |

Người câu cá phải giả thiết rằng không con cá nào mách cho con khác biết về lưỡi câu của ông. Chủ nhân cây đèn phải giả thiết rằng đàn bướm không cùng chui ra từ một tủ quần áo.

::: {.verse}
**Xếp thư**

| Đừng nhìn vương miện, quả nho,
| Đừng nhìn sao rụng mà lo nghĩ nhiều.
| Trước tiên hỏi thử một điều:
| Đếm trong mấy lượt, hay liều đợi may?
| Số lần thử đã biết ngay,
| Hay ta chỉ có trong tay trung bình?
| Sau cùng, mỗi lượt một mình,
| Hỏi xem xác suất nguyên hình hay không.
:::

## Mười lần gieo, hai cách đọc

Trong bảng có hai bức thư nói về mặt sáu, và Alice đặt hai bức chồng lên nhau. Một bức đếm số mặt sáu trong mười lần gieo, bức kia đếm số lần gieo cho đến mặt sáu thứ ba. Hãy lấy một dải mười lần gieo. Nếu trên dải có ít nhất ba mặt sáu, thì mặt sáu thứ ba đã đến, chậm nhất là ở lần thứ mười. Còn nếu mặt sáu thứ ba đến chậm nhất ở lần thứ mười, thì trên dải có ít nhất ba mặt sáu. Hai câu ấy nói về cùng một biến cố.

![Hình 4. Một dải mười lần gieo. Người đọc phía trên đếm mặt sáu, người đọc phía dưới đợi mặt sáu thứ ba.](figs/04-vi.svg)

Vì thế hai tấm thẻ khác nhau phải cho cùng một con số. Tấm thẻ nhị thức nói:

| Số mặt sáu trong mười lần gieo | 0 | 1 | 2 | từ 3 trở lên |
|---|---:|---:|---:|---:|
| Xác suất | 0,1615 | 0,3230 | 0,2907 | 0,2248 |

Còn tấm thẻ nhị thức âm nói:

| Mặt sáu thứ ba ở lần gieo | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xác suất | 0,0046 | 0,0116 | 0,0193 | 0,0268 | 0,0335 | 0,0391 | 0,0434 | 0,0465 |

Tám con số của bảng thứ hai cộng lại đúng bằng 0,2248. Đợi mặt sáu thứ ba và đếm số mặt sáu là hai cách đọc cùng một dải gieo.

## Những cánh cửa giữa các tấm thẻ

Các tấm thẻ còn họ hàng với nhau theo cách khác nữa. Một phép thử Bernoulli là phân phối nhị thức với $n=1$. Phân phối hình học là phân phối nhị thức âm với $r=1$. Hai cánh cửa này lúc nào cũng mở, đi qua chẳng mất gì.

Hai cánh cửa khác dẫn đến một tấm thẻ đơn giản hơn và chỉ gần đúng. Nếu nắm thăm chỉ là một phần nhỏ của chiếc bình, ta có thể coi như thăm được thả lại. Nếu có nhiều phép thử và xác suất nhỏ, ta có thể quên hết, chỉ giữ trung bình. Với bảy người khiêng kiệu và phố Đèn Lồng, ta đi qua được cả hai cửa:

| Số người khiêng của phố Đèn Lồng | $\operatorname{Hyp}(500,10,7)$ | $\operatorname{Bin}(7,\frac1{50})$ | $\operatorname{Poisson}(0{,}14)$ |
|---|---:|---:|---:|
| không ai | 0,8674 | 0,8681 | 0,8694 |
| một người | 0,1254 | 0,1240 | 0,1217 |

Chỉ có cột đầu là đúng hoàn toàn. Tấm thẻ nhị thức quên rằng lá thăm đã rút thì không còn trong bình nữa. Tấm thẻ Poisson còn quên cả việc chỉ rút có bảy lá, và chỉ giữ lại trung bình $7\cdot\frac1{50}=0{,}14$. Với chiếc bát nho khô và hạt dẻ thì cả hai cửa đều đóng, vì ba trong mười không phải là một phần nhỏ, và $\frac6{10}$ không phải là một xác suất nhỏ.

![Hình 5. Sáu tấm thẻ và những cánh cửa. Mũi tên nét đứt dẫn đến một phân phối chỉ gần đúng. Mũi tên xanh hai đầu nối hai phân phối khác nhau nhưng cùng trả lời được một câu hỏi.](figs/05-vi.svg)

## Bức thư không có thẻ

Còn lại một bức. "Tháng này sẽ có bao nhiêu phố khác nhau được làm vua?"

Oliver thích bức này ngay. Có 50 phố, và trong 30 buổi sáng, mỗi phố được ít nhất một vương miện với xác suất $1-(\frac{49}{50})^{30}\approx0{,}455$. Số phép thử đã định trước, xác suất lúc nào cũng như nhau, thế thì tấm thẻ phải là $\operatorname{Bin}(50;0{,}455)$ với trung bình 22,7. Cậu cược thêm lần nữa. Bà thư ký đặt ngón tay vào cuối bảng của cậu.

| Số phố khác nhau trong tháng | tối đa 20 | 21 đến 25 | 26 đến 30 | hơn 30 |
|---|---:|---:|---:|---:|
| Theo tấm thẻ nhị thức | 0,265 | 0,520 | 0,201 | 0,014 |
| Con số đúng | 0,111 | 0,829 | 0,060 | 0 |

Theo tấm thẻ thì có tháng hơn 30 phố được làm vua. Nhưng một tháng chỉ có 30 buổi sáng. Oliver mới đọc có một nửa câu hỏi thứ ba. Xác suất của các phố thì như nhau, nhưng các phố không độc lập với nhau, vì sáng nào phố này làm vua thì 49 phố kia mất buổi sáng ấy. Đây cũng không phải là một nắm thăm, vì một phố có thể đến lượt hai lần.

![Hình 6. Số phố khác nhau trong một tháng. Các cột là con số đúng, các vạch là của tấm thẻ sai.](figs/06-vi.svg)

Bức thư này không có tấm thẻ nào. Dòng cuối của bảng phải tính công phu, lần lượt từng buổi sáng, và máy tính đã làm việc ấy: nếu đến nay đã có $j$ phố khác nhau làm vua, thì sáng sau có thêm một phố mới với xác suất $\frac{50-j}{50}$. Nhưng không phải cái gì cũng sai. Trung bình 22,7 là đúng, vì cộng các trung bình thì không cần độc lập. Khi không có thẻ nào hợp, ta quay về đầu chương, với những dải ô và những trung bình nhỏ cộng lại.

Đến chiều, chiếc giỏ đã rỗng, còn Oliver thì có hai buổi tối rửa bát trước mặt.

Sáng hôm sau, cậu không ngồi trên ghế dài. Mấy hôm nay cậu không đến đó nữa, vì chiếc bình có để ý ai ngồi ai không đâu. Cậu đang đứng trong bếp, nước ngập đến khuỷu tay, thì có người gõ cửa và gọi tên một anh thủy thủ. Một lúc sau cậu mới nhớ ra: người được gọi chính là mình. Đó là buổi sáng thứ 47 kể từ khi cậu giữ lá thăm. Cứ 100 người thì khoảng 9 người được làm vua trong chừng ấy buổi sáng, nên ở nhà rút thăm chẳng ai đi tìm lý do. Người đàn ông có chiếc đệm, nay đã có 946 vạch trên tường, bắt bàn tay ướt của cậu.

Vương miện sụp xuống tận tai. Làm vua thì được giao việc nướng bánh cho cả phố, và phố Đèn Lồng đã nướng. Nhưng hóa ra vua không được giao cho ai món nợ thua cược, nên tối hôm ấy người ta thấy một ông vua cầm khăn lau bát. Đến chín giờ, tiếng cồng vang lên như mọi tối, và vương miện trở về chiếc móc trong nhà rút thăm.

## Con đường đã đi

![Hình 7. Các bước của truyện này, từ ba chồng thư đến chiếc giỏ rỗng.](figs/07-vi.svg)

::: {.verse}
**Ông vua trong bếp**

| Ngồi hoài chẳng thấy tên mình,
| Thôi không ngồi nữa, chiếc bình biết đâu.
| Đánh giày, chải tóc từ lâu,
| Đến khi được gọi, bát lau nửa chừng.
| Mũ to sụp xuống cũng mừng,
| Chín giờ cồng đánh, xin ngừng làm vua.
:::

Sáng hôm sau lại có tiếng gõ cửa. Bà thư ký đến xin buổi tối nghỉ duy nhất trong năm của mình, và phải có người trông vương miện đến sáng. Trong chạn có gạo, bà bảo, có cả một con xúc xắc ở đâu đó, còn sáu tấm thẻ vẫn ở trên tường. Khi ta không tính nữa mà bắt tay vào gieo, sáu tấm thẻ ấy đúng đến đâu?

## Bí mật toán học

> **Sáu phân phối.** Đặt $q=1-p$. Với những giá trị $k$ có thể xảy ra trong từng trường hợp,
>
> $$\begin{aligned}\operatorname{Ber}(p):&\quad\mathbb{P}(X=1)=p,\ \ \mathbb{P}(X=0)=q\\ \operatorname{Bin}(n,p):&\quad\mathbb{P}(X=k)=\binom nk p^kq^{n-k}\\ \operatorname{Geom}(p):&\quad\mathbb{P}(X=k)=q^{k-1}p\\ \operatorname{NegBin}(r,p):&\quad\mathbb{P}(X=k)=\binom{k-1}{r-1}p^rq^{k-r}\\ \operatorname{Hyp}(N,K,n):&\quad\mathbb{P}(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}\\ \operatorname{Poisson}(\lambda):&\quad\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!\end{aligned}$$
>
> **Hai cửa luôn mở.** $\operatorname{Ber}(p)=\operatorname{Bin}(1,p)$ và $\operatorname{Geom}(p)=\operatorname{NegBin}(1,p)$.
>
> **Hai cửa trong giới hạn.** $\operatorname{Hyp}(N,K,n)$ tiến tới $\operatorname{Bin}(n,p)$ nếu $n$ cố định, $N\to\infty$ và $\frac KN\to p$. $\operatorname{Bin}(n,p)$ tiến tới $\operatorname{Poisson}(\lambda)$ nếu $n\to\infty$ và $np\to\lambda$.
>
> **Đếm và đợi.** Trong một dãy phép thử, gọi $X_n$ là số lần thành công trong $n$ phép thử đầu, và $T_r$ là thứ tự của phép thử có lần thành công thứ $r$. Khi đó $\{X_n\ge r\}=\{T_r\le n\}$, nên
>
> $$\mathbb{P}(X_n\ge r)=\mathbb{P}(T_r\le n)$$

Cách đọc các ký hiệu: dấu ngoặc nhọn chỉ một biến cố, chẳng hạn $\{T_r\le n\}$ gồm tất cả những gì có thể xảy ra mà lần thành công thứ $r$ đến chậm nhất ở phép thử thứ $n$. Đẳng thức này đúng với mọi dãy phép thử, kể cả khi chúng không độc lập. Chỉ khi dùng hai tấm thẻ ta mới cần các phép thử độc lập có cùng xác suất. Các công thức trên là của năm truyện trước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối gắn với mô hình | Một chiếc bình, năm bức thư, năm tấm thẻ | Không chọn theo chữ trong câu chuyện |
| Câu hỏi thứ nhất | Dải ô có điểm cuối, hay dải ô kéo đến một vương miện | Phân biệt đếm với đợi |
| Câu hỏi thứ hai | Đàn bướm đêm mà ta chỉ biết trung bình | Tìm ra tấm thẻ Poisson |
| Câu hỏi thứ ba | Lá thăm có được thả lại không? | Phân biệt phép thử độc lập với một nắm thăm |
| Đếm và đợi | Hai người đọc cùng mười lần gieo | Đổi một quãng đợi thành một phép đếm có điểm dừng |
| Không có thẻ | 31 phố làm vua trong 30 buổi sáng | Xem tấm thẻ cho phép những gì |

## Thử nghĩ xem

1. Mỗi số đếm sau đây hợp với tấm thẻ nào? Số lá cơ trong 5 lá bài lấy từ bộ 52 lá, trong đó có 13 lá cơ. Số lần tung một đồng xu cân đối cho đến mặt ngửa đầu tiên. Số mặt ngửa trong 20 lần tung.
2. Tung một đồng xu cân đối cho đến mặt ngửa thứ hai. Xác suất phải tung hơn năm lần là bao nhiêu? Hãy đếm thay vì đợi.
3. Một biến ngẫu nhiên có trung bình 4 và phương sai 4. Oliver bảo đó chắc chắn là $\operatorname{Poisson}(4)$. Hãy xem $\operatorname{NegBin}(2,\frac12)$ rồi trả lời cậu.

::: {.answers}
**Lời giải.** 1. $\operatorname{Hyp}(52,13,5)$, $\operatorname{Geom}(\frac12)$ và $\operatorname{Bin}(20,\frac12)$. 2. Phải tung hơn năm lần nếu năm lần đầu có nhiều nhất một mặt ngửa. Trong 32 dải có một dải không có mặt ngửa nào và năm dải có một mặt ngửa, nên xác suất là $\frac6{32}=\frac3{16}$. 3. Với $\operatorname{NegBin}(2,\frac12)$, ta có $\frac1p=2$, nên trung bình là $2\cdot2=4$ và phương sai là $2\cdot\frac12\cdot4=4$. Hai con số ấy chưa đủ để quyết định. Giá trị nhỏ nhất thì giúp được: lần thành công thứ hai không bao giờ đến trước phép thử thứ 2, còn một biến ngẫu nhiên có phân phối Poisson thì có thể bằng 0.
:::

## Ghi chú lịch sử

**Có trước cái tên.** Phân phối của một nắm thăm không trả lại đã có trước cái tên của mình gần ba trăm năm. Đó là lời giải của một bài toán mà Christiaan Huygens in năm 1657 trong cuốn sách nhỏ về các trò chơi may rủi, rồi Jacob Bernoulli và Abraham de Moivre giải cho trường hợp tổng quát. Còn cái tên "phân phối siêu bội" thì có trong nhan đề một bài báo năm 1936. Tên "phân phối nhị thức âm" xuất hiện năm 1920, trong một bài báo của Major Greenwood và Udny Yule về những lần ốm và tai nạn lặp lại nhiều lần.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", trang H và trang N, MacTutor.*
