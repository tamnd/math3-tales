---
title: Con tem bốn xu và con tem năm xu
form: 2
quote: "Tem thì liếm ở mặt sau. Mọi lời phàn nàn về mặt trước, chúng tôi không nhận."
by: "Thông báo ở bưu điện dưới chân vách đá"
---

Ngày trước, một bà cô tặng ông giữ đèn cả một ngăn kéo đầy tem, rồi từ đó không viết cho ông lá thư nào nữa. Có đến mấy trăm con, nhưng chỉ có hai loại, tem bốn xu và tem năm xu. Gửi lá thư cho thợ làm gạch hết $23$ xu. Oliver xếp tem lên bàn bếp đủ mọi kiểu cho đến khi vừa khớp. Hai con bốn xu và ba con năm xu làm thành $8+15=23$.

"Vậy số tiền nào ta cũng trả được," cậu nói. Ông giữ đèn hỏi xin mười một xu.

Mười một thì không xếp được. Hai con năm xu thì thiếu, ba con thì thừa. Lấy một con năm xu thì còn sáu xu, lấy hai con thì còn một xu, không lấy con nào thì còn mười một, và chẳng số nào trong đó xếp được bằng tem bốn xu. Alice lập một bảng. Cô bé ghi những số trả được:

| Số xu | $4$ | $5$ | $8$ | $9$ | $10$ | $12$ | $13$ | $14$ | $15$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số tem bốn xu | $1$ | $0$ | $2$ | $1$ | $0$ | $3$ | $2$ | $1$ | $0$ |
| Số tem năm xu | $0$ | $1$ | $0$ | $1$ | $2$ | $0$ | $1$ | $2$ | $3$ |

Thiếu các số $1$, $2$, $3$, $6$, $7$ và $11$. Nhưng từ $12$ trở đi thì không còn chỗ trống nào. Cô đã thử hết các số đến $20$ thì con mèo Euclid nằm ườn ra trên đống tem. Lúc nó đứng dậy, trên lông nó dính đúng chín xu tem.

![Hình 1. Các số tiền từ 1 đến 20. Đèn cháy ở chỗ nào thì số tiền ở đó trả được.](figs/01-vi.svg)

Có phải cứ thế mãi không? *Mọi* số tiền từ $12$ trở lên: nói đến "mọi" là phải nhờ đến cầu thang. Ở bậc $n$ ta treo câu "trả được $n$ xu". Rồi ta cần một ngọn đèn đầu và một cánh tay.

## Cánh tay dài bốn bậc

Ở đây lấy đâu ra cánh tay? Nếu trả được $12$ xu thì điều đó cho biết gì về $13$? Trong ngăn kéo không có con tem một xu nào để thêm vào. Nhưng thêm một con tem bốn xu thì được, và con tem ấy đưa ta lên bốn bậc: ai trả được $12$ thì cũng trả được $16$, ai trả được $13$ thì cũng trả được $17$. Cánh tay ấy tốt ở mọi bậc. Có điều nó dài hơn những cánh tay trên vách đá, và vươn qua đầu ba ngọn đèn.

Thế là Oliver thắp đèn số $12$, trên giấy thôi, rồi để các cánh tay làm việc. *Những đèn nào sẽ cháy? Bạn hãy đoán trước.*

![Hình 2. Chỉ thắp đèn số 12, và cánh tay nào cũng dài bốn bậc. Bốn ngọn mới có một ngọn cháy.](figs/02-vi.svg)

$16$, $20$, $24$ và cứ thế, bốn ngọn mới có một ngọn cháy. Ở giữa vẫn tối, vì không cánh tay nào vươn tới đó. Một que diêm thì cậu không đi đến đâu được. Alice đếm những ngọn còn tối trước số $16$, có ba ngọn, và cô lấy thêm ba que diêm.

![Hình 3. Bốn que diêm cho các đèn 12, 13, 14 và 15. Bây giờ, từ số 16 trở đi, ngọn nào cũng có một ngọn đang cháy ở dưới bốn bậc.](figs/03-vi.svg)

Đèn số $16$ lấy lửa từ số $12$, đèn số $17$ từ số $13$, đèn số $18$ từ số $14$, đèn số $19$ từ số $15$. Đèn số $20$ lấy lửa từ số $16$, mà ngọn này thì đã cháy. Bốn que diêm là bốn số tiền $12=4+4+4$, $13=4+4+5$, $14=4+5+5$ và $15=5+5+5$. Vậy mọi số tiền từ $12$ trở lên đều trả được.

Đây vẫn là quy nạp, nhưng bước quy nạp nhìn lại xa hơn. Để chứng tỏ trả được $n$ xu, ta đã không dùng khẳng định cho $n-1$. Ta dùng khẳng định cho $n-4$, chẳng hạn với $20$ xu thì dùng $16$ xu. Một chứng minh mà trong bước quy nạp được dùng *tất cả* các trường hợp nhỏ hơn gọi là chứng minh bằng **quy nạp mạnh**. Cánh tay nhìn lại bốn bậc, nên phải có bốn ngọn liền nhau cháy sẵn thì các cánh tay mới lo được phần còn lại.

::: {.verse}
**Bốn que diêm**

| Một que thắp một ngọn thôi,
| Tay dài bốn bậc, bỏ rơi ba đèn.
| Cầu thang như lược, nhìn lên
| Một đèn vừa sáng, tối liền cả ba.
| Thêm ba que nữa thôi mà,
| Ngọn nào xin lửa cũng là có ngay.
:::

## Cách đổi tem của Oliver

Oliver không vui vì ba que diêm phải thêm. Cậu ngồi trước $12$ xu của mình, ba con tem bốn xu, và nhất định thử làm ra $13$ từ đó. Rồi cậu bỏ đi một con bốn xu và đặt một con năm xu vào chỗ ấy.

Ông giữ đèn đếm. Bớt bốn xu, thêm năm xu, thế là nhiều hơn một xu. Từ $13$ sang $14$ lại làm được, rồi từ $14$ sang $15$. Khi ấy trên bàn là ba con năm xu, không còn con bốn xu nào để đổi. Oliver nhìn mặt bàn một lúc lâu. Ba con năm xu là $15$. *Vậy $16$ là gì?*

![Hình 4. Cách đổi tem của Oliver. Một con bốn xu thành một con năm xu. Nếu hết tem bốn xu thì ba con năm xu thành bốn con bốn xu.](figs/04-vi.svg)

Cậu bỏ ba con năm xu đi và đặt xuống bốn con bốn xu. Lại nhiều hơn một xu, và cách này thì lúc nào cũng làm tiếp được. Nếu trên bàn có con bốn xu, hãy đổi con ấy lấy một con năm xu. Nếu không có con bốn xu nào thì trên bàn chỉ có tem năm xu, và vì số tiền ít nhất là $12$ nên có ít nhất ba con. Hãy đổi ba con năm xu lấy bốn con bốn xu.

Đây là cánh tay kiểu cũ, từ mỗi bậc sang bậc liền sau, mà với kiểu ấy thì một que diêm là đủ. "Cậu đòi những bốn que," Oliver nói với Alice, rồi cất ba que diêm vào hộp. Cả hai đều có lý. Cậu bớt được ba que diêm, nhưng đổi lại phải xét hai trường hợp.

## Bước hụt

Bốn que diêm đã được việc, vậy bắt đầu thấp hơn một chút thì ba que có đủ không? Đây là chứng minh Oliver thử tiếp theo. *Ta trả được $8=4+4$, $9=4+5$ và $10=5+5$. Ai trả được một số tiền thì trả được thêm bốn xu. Vậy mọi số tiền từ $8$ trở lên đều trả được.*

Lúc đầu ông giữ đèn đã hỏi xin mười một xu mà không có. Vậy trong mấy dòng trên phải có một dòng sai. Dòng nào?

![Hình 5. Ba que diêm ở 8, 9 và 10. Đèn số 12 lấy lửa từ số 8, nhưng cánh tay vươn đến số 11 lại bắt đầu ở số 7.](figs/05-vi.svg)

$12$ có được từ $8$, $13$ từ $9$, $14$ từ $10$. Nhưng $11$ thì phải lấy từ $7$, mà đèn số $7$ tối. Không cánh tay nào hỏng cả. Cánh tay ở số $7$ chỉ không có lửa để trao, nên $11$ vẫn tối. Số $15$ thì có cách khác, là ba con năm xu, nhưng chứng minh của Oliver không biết điều đó. Dòng sai là dòng cuối, "vậy mọi số tiền từ $8$ trở lên". Dòng ấy nhìn lại bốn bậc ở một nơi mới chỉ có ba ngọn cháy.

Có một cách thử đơn giản cho những bước nhìn lại. Hãy đến ngọn đèn đầu tiên không ai thắp bằng tay, và xem ngọn ấy lấy lửa ở đâu.

| Bước quy nạp dùng gì | Cần mấy que diêm | Ví dụ |
|---|---|---|
| Trường hợp thấp hơn một bậc | một | Cách đổi tem của Oliver, từ $12$ |
| Trường hợp thấp hơn bốn bậc | bốn, ở bốn bậc liền nhau | Tem của Alice, từ $12$ đến $15$ |
| Một trường hợp nhỏ hơn, không biết là trường hợp nào | mỗi ngọn không lấy lửa được từ bên dưới cần một que | các số nguyên tố, ở phần tiếp theo |

## Chín mươi hỏi chín và mười

Với tem thì ta biết phải nhìn lại bao xa. Không phải lúc nào cũng được như vậy.

Số nguyên tố là số lớn hơn $1$ chỉ chia hết cho $1$ và cho chính số ấy. Giáo sư Abel nói rằng mỗi số tự nhiên từ $2$ trở lên là số nguyên tố, hoặc là tích của các số nguyên tố. Ông hỏi làm sao thắp được đèn số $90$. Đèn số $89$ ở ngay bên dưới và đang cháy, vì $89$ là số nguyên tố. Nhưng điều ấy có giúp được gì không? Số $89$ chẳng dính dáng gì đến các ước của $90$.

Alice viết $90=9\cdot10$. Bây giờ ta cần hai ngọn $9$ và $10$, mà hai ngọn ấy ở mãi bên dưới. Nếu cả hai cháy thì $9=3\cdot3$ và $10=2\cdot5$, ghép lại được $90=3\cdot3\cdot2\cdot5$.

![Hình 6. Đèn số 90 lấy lửa từ số 9 và số 10. Ngọn ngay bên dưới, số 89, không giúp được gì.](figs/06-vi.svg)

Với mỗi số $n$ cũng vậy. Nếu $n$ là số nguyên tố thì không ngọn nào bên dưới cho nó lửa. Ta thắp nó bằng tay: "$n$ là số nguyên tố" đã đúng là điều cần chứng minh rồi. Vậy ở đây mỗi số nguyên tố tốn một que diêm, và không có que cuối cùng.

Nếu $n$ không phải số nguyên tố thì có một số khác $1$ và khác $n$ mà $n$ chia hết cho nó, như $90$ chia hết cho $9$. Vậy $n$ là tích của hai số, cả hai lớn hơn $1$ và nhỏ hơn $n$. Là hai số nào thì ta không biết trước. Nhưng nếu *tất cả* các đèn từ số $2$ đến số $n-1$ đều cháy thì hai ngọn kia cũng cháy. Mỗi số trong hai số ấy là số nguyên tố hoặc là tích của các số nguyên tố, nên $n$ cũng thế.

Alice cũng có thể bắt đầu bằng $90=6\cdot15$. Tách theo cách khác thì có ra đúng những số nguyên tố ấy không? Đó là chuyện khác, ở đây ta để ngỏ.

## Làm thế có được không?

Giả sử tất cả các đèn bên dưới đều cháy, nghe hơi tham. Đây có phải một nguyên lý mới, mà ta lại phải tin thêm lần nữa?

Chỉ cần treo lên các bậc một câu khác. Ở bậc $n$ bây giờ là câu: "Mọi đèn từ đầu đến số $n$ đều cháy." Câu này thắp câu liền sau theo cách cũ. Nếu mọi đèn từ đầu đến số $k$ đều cháy thì đèn số $k+1$ lấy được lửa từ đâu đó trong số ấy, và thế là mọi đèn từ đầu đến số $k+1$ đều cháy. Vậy quy nạp mạnh chính là quy nạp của mục 7.1 với một câu dài hơn. Ta khẳng định nhiều hơn, nên cũng được dùng nhiều hơn, như với cột đèn ở mục 7.2.

## Con đường đã đi

![Hình 7. Cái gì dựa vào cái gì. Muốn có mọi số tiền từ 12 trở lên thì cần cánh tay dài, đủ số que diêm và phép quy nạp cũ.](figs/07-vi.svg)

::: {.verse}
**Số chín mươi**

| Chín mươi hỏi bậc kề bên,
| Tám mươi chín đứng lặng yên, không lời.
| Mười và chín ở xa vời
| Lại là hai ngọn được mời sang đây.
| Đèn qua rồi, chớ tắt ngay:
| Biết đâu ngọn tới hỏi vay ngọn nào.
:::

Lá thư gửi thợ làm gạch lên đường với năm con tem. Sáng hôm sau, dưới khe cửa nhà ông giữ đèn có một lá thư khác, không tem, không tên người gửi. Trong thư chỉ có một dòng: *Có một ngọn đèn của ông không bao giờ cháy.* Mặt ông giữ đèn trắng bệch như tờ giấy. Đèn thì nhiều vô hạn. Ông phải bắt đầu tìm ngọn đèn ấy từ đâu, và có cách nào không cần đi xem mà vẫn biết lá thư nói sai không?

## Bí mật toán học

> **Quy nạp mạnh.** Với mỗi số tự nhiên $n\ge m$, cho $P(n)$ là một mệnh đề. Giả sử với mỗi $n\ge m$, ta chứng tỏ được $P(n)$ khi được dùng tất cả các mệnh đề cho những số nhỏ hơn, $P(m),P(m+1),\dots,P(n-1)$. Khi đó $P(n)$ đúng với mọi $n\ge m$.
>
> **Số que diêm.** Nếu lập luận cho $n$ nhìn lại $r$ bậc, đến $P(n-r)$, thì lập luận ấy không nói gì về $r$ số đầu tiên $m,m+1,\dots,m+r-1$. Những số này phải được chứng tỏ riêng.
>
> **Tem.** Mỗi số tự nhiên $n\ge12$ viết được thành $n=4a+5b$ với $a$ và $b$ là các số tự nhiên. Với $n=11$ thì không viết được.
>
> **Số nguyên tố.** Mỗi số tự nhiên $n\ge2$ là số nguyên tố hoặc là tích của các số nguyên tố.

$a$ là số con tem bốn xu, $b$ là số con tem năm xu, và cả hai có thể bằng $0$. Trong câu đầu không thấy ngọn đèn đầu tiên. Ngọn ấy nằm ẩn bên trong: với $n=m$ thì chưa có mệnh đề nào để dùng, nên $P(m)$ phải được chứng tỏ mà không nhờ vào đâu cả.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cánh tay dài | Thêm một con tem, lên bốn bậc | Những bước dùng một trường hợp ở xa bên dưới |
| Đủ số que diêm | Chiếc lược, bốn ngọn mới cháy một | Bước nhìn lại bao nhiêu bậc thì cần bấy nhiêu ngọn đầu liền nhau |
| Ngọn đầu tiên không có que diêm | Đèn số $11$ hỏi đèn số $7$ | Tìm chỗ sai của một chứng minh |
| Tất cả các đèn bên dưới | Chín mươi hỏi chín và mười | Khi không biết sẽ cần trường hợp nào |
| Một câu dài hơn | "Mọi đèn từ đầu đến số $n$ đều cháy" | Quy nạp mạnh không phải nguyên lý mới |
| Hai cách đều tốt | Ba con năm xu thành bốn con bốn xu | Bước xét nhiều trường hợp hơn có thể cần ít que diêm hơn |

## Thử nghĩ xem

1. Bây giờ trong ngăn kéo có tem ba xu và tem bảy xu. Trong các số tiền từ $1$ đến $15$, những số nào không trả được? Bước "thêm một con ba xu" cần mấy que diêm, và làm được từ đâu?
2. Mỗi số tự nhiên từ $1$ trở lên là tổng của những số *khác nhau* trong dãy $1,2,4,8,16,\dots$ Hãy viết $13$ và $22$ như thế. Rồi lấy số lớn nhất của dãy không vượt quá $n$. Vì sao phần còn lại nhỏ hơn số ấy, và từ đó có chứng minh như thế nào?
3. Những đèn nào cháy nếu cánh tay nào cũng dài hai bậc, và có người chỉ thắp đèn số $0$ và đèn số $5$?

::: {.answers}
**Lời giải.** 1. Không trả được $1$, $2$, $4$, $5$, $8$ và $11$. Bước này nhìn lại ba bậc nên cần ba que diêm liền nhau: $12=3+3+3+3$, $13=3+3+7$, $14=7+7$. Từ $12$ trở lên số nào cũng trả được. 2. $13=8+4+1$ và $22=16+4+2$. Nếu phần còn lại không nhỏ hơn số đã lấy thì hai lần số ấy vẫn không vượt quá $n$, mà hai lần số ấy cũng nằm trong dãy. Vậy phần còn lại nhỏ hơn. Phần ấy hoặc bằng $0$, hoặc theo quy nạp mạnh là tổng của những số khác nhau trong dãy, và số đã lấy không có trong đó. 3. Mọi đèn mang số chẵn từ $0$ trở lên, và mọi đèn mang số lẻ từ $5$ trở lên. Đèn số $1$ và số $3$ vẫn tối.
:::

## Ghi chú lịch sử

**Năm xu và mười bảy xu.** Nhà toán học Anh James Joseph Sylvester hay gửi câu đố cho tờ *Educational Times*. Một câu như sau: "Tôi có rất nhiều tem, chỉ gồm loại 5d và loại 17d. Số tiền lớn nhất mà tôi không thể ghép được từ hai loại ấy là bao nhiêu?" Chữ d là ký hiệu của đồng xu Anh. Đáp số là $63$ xu, và $63=5\cdot17-5-17$. Với tem của ông giữ đèn, cũng phép tính ấy cho $4\cdot5-4-5=11$, đúng bằng số xu ông đã hỏi xin. Truyện này mới chứng tỏ điều đó cho tem bốn xu và năm xu, chưa chứng minh quy tắc cho những cặp khác.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Joseph Sylvester", MacTutor History of Mathematics Archive.*

**Bốn mươi ba miếng gà.** Từ năm 1979, một chuỗi cửa hàng ăn bán những miếng gà rán, và ít lâu sau người ta mua được theo hộp $6$, $9$ và $20$ miếng. Các nhà toán học hỏi: có thể mua vừa đúng những số miếng nào? Số lớn nhất không mua được là $43$. Sau đó là sáu số liền nhau mua được: $44=6+9+9+20$, rồi $45$, $46$, $47$, $48$ và $49$ cũng được. Từ đó trở đi, chỉ cần thêm một hộp sáu miếng. Đây lại là cầu thang của ông giữ đèn, với những cánh tay dài sáu bậc và sáu que diêm.

*Nguồn: Scott T. Chapman và Christopher O'Neill, "Factoring in the Chicken McNugget monoid", arXiv 1709.01606.*
