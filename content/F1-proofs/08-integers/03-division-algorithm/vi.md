---
title: Chiếc xe cuối cùng
form: 2
quote: "Năm viên, không kéo. Bảy viên, không kéo. Tôi là lừa chứ có phải cái cân đâu mà thêm bớt."
by: "Con lừa, theo lời dịch của bác thợ đá"
---

Con lừa trong bãi của bác thợ đá chỉ biết một con số, đó là sáu. Xe chở sáu viên thì lừa tự cất bước. Chở bảy viên thì lừa ngồi bệt xuống. Chở năm viên thì lừa ngoái đầu lại, nhìn cho đến khi người ta phải ngượng. Thế nên xe nào bác cũng xếp đúng sáu viên, đến lúc không xếp đầy được xe nào nữa thì chỗ đá còn lại nằm trên mặt đất, cạnh cổng.

Sáng nọ có $47$ viên phải chuyển ra chân cầu, và giáo sư Abel nhận việc dắt lừa. Alice, Oliver và bác thợ đá cùng tính xem phải chở mấy chuyến, rồi trước khi đi ăn sáng, mỗi người treo một tờ phiếu lên cổng.

| Phiếu của | Số xe đầy | Số viên còn lại | Cộng lại |
|---|---:|---:|---|
| Alice | $7$ | $5$ | $7\cdot6+5=47$ |
| Oliver | $6$ | $11$ | $6\cdot6+11=47$ |
| bác thợ đá | $8$ | $-1$ | $8\cdot6-1=47$ |

Oliver đói bụng nên bỏ dở việc đếm. Còn bác thợ thì nghĩ sẵn trong đầu chiếc xe thứ tám, thiếu một viên, bác định sang hàng xóm mượn. Giáo sư cộng lại từng tờ. Cả ba phiếu đều ra $47$. Chẳng ai tính sai, vậy mà ông vẫn chưa biết mình phải đi mấy chuyến.

Phải đặt thêm điều kiện gì để chỉ còn một tờ là đúng?

::: {.verse}
**Ba tờ phiếu**

| Bảy xe, còn lẻ năm viên.
| Sáu xe, mười một nằm bên cổng này.
| Tám xe, thiếu một, đi vay.
| Con lừa đếm sáu, đi ngay tức thì.
:::

![Hình 1. Ba tờ phiếu cho 47 viên đá. Phiếu nào cộng lại cũng đúng.](figs/01-vi.svg)

## Phần dư cho ra phần dư

Còn mười một viên thì vẫn xếp đầy được thêm một xe. Vậy mười một chưa phải là phần dư. Còn $-1$ viên thì có còn gì đâu, đúng hơn là đang thiếu. Phiếu của Alice là tờ không ai sửa cho tốt hơn được. Số viên còn lại của cô không âm, mà cũng không đủ một xe.

Vậy ta đòi hai điều ở số viên còn lại: **không nhỏ hơn $0$**, và **ít hơn một xe**. Khi ấy số xe đầy gọi là **thương**, số viên còn lại gọi là **số dư**. Với $47$ viên đá và xe chở $6$ viên, thương là $7$, số dư là $5$.

Nghe cứ như bài lớp ba. Nhưng quyển sách này luôn hỏi thêm một câu. Làm sao biết được rằng với số viên đá nào cũng có một tờ phiếu như thế, và không bao giờ có hai tờ?

## Lúc nào cũng có, và chỉ có một

Hãy ghi lại số viên còn lại sau $0$ xe, sau $1$ xe, rồi cứ thế tiếp tục.

![Hình 2. Số viên còn lại sau 0, 1, 2, ... xe. Mỗi xe lấy đi sáu viên. Dải màu cam có sáu ô từ 0 đến 5, và đúng một số rơi vào dải ấy.](figs/02-vi.svg)

Trước hết, **có ít nhất một tờ**. Trong những số vừa ghi, có số không âm, chẳng hạn chính số $47$ ở đầu. Điều 8 trên tấm bảng ở truyện 8.1 nói rằng trong các số không âm ấy có số nhỏ nhất. Liệu số nhỏ nhất đó có từ $6$ trở lên không? Nếu có thì xếp thêm được một xe nữa, số viên còn lại sẽ nhỏ hơn mà vẫn không âm. Nhưng ta đang cầm số nhỏ nhất rồi. Vậy số ấy bé hơn $6$, và đó chính là số ta cần.

Sau nữa, **không có tờ thứ hai**. Giả sử hai người mang đến hai tờ phiếu hợp lệ cho cùng một đống đá. Hai số dư đều nằm từ $0$ đến $5$, nên hơn kém nhau chưa đến $6$. Mặt khác, hai số bất kỳ trong dãy vừa ghi hơn kém nhau một số nguyên lần xe: $0$, $6$, $12$, ... Trong những số này, chỉ có $0$ là bé hơn $6$. Vậy hai số dư bằng nhau, và số xe cũng phải bằng nhau.

Lập luận ấy chẳng cần gì riêng ở số $47$ hay số $6$, chỉ cần số ban đầu không âm. Với $a\ge0$ viên đá và xe chở $b$ viên, ta cũng có đúng một số $q$ và đúng một số $r$ thỏa mãn

$$a=q\cdot b+r\qquad\text{và}\qquad 0\le r<b.$$

Ở trường, đây là **phép chia có dư**. Nhiều sách gọi là **thuật toán chia**, tuy đây thật ra là một định lý. Thuật toán là một dãy bước đã định sẵn. Ở đây các bước là những chiếc xe: cứ xếp hết xe này đến xe khác thì tìm ra hai số.

Số viên đá có thể rất ít. Có $6$ viên mà xe chở được tận $47$ viên thì không xe nào đầy, và cả sáu viên còn lại: $6=0\cdot47+6$. Chỉ một loại xe là không dùng được. Có lần Oliver đóng lừa vào chiếc xe đã rơi mất đáy. Xe ấy chở được $0$ viên. Xếp mãi, xếp mãi, chỗ đá còn lại chẳng vơi đi viên nào. Mà cũng chẳng có số dư nào vừa không nhỏ hơn $0$ vừa nhỏ hơn $0$. Cho nên $b$ phải khác $0$.

## Món nợ bốn mươi bảy viên

Một tuần sau, mọi chuyện lộn ngược. Bãi đá nợ thợ làm cầu $47$ viên, và trong sổ của bác, đó là số $-47$. Oliver có ngay đáp số. "Vẫn thế, chỉ thêm dấu trừ," cậu nói. "Thương là âm bảy, số dư là âm năm." Cộng lại thì đúng, vì $(-7)\cdot6-5=-47$. Nhưng số dư $-5$ nghĩa là đang thiếu, mà ta vừa giao hẹn rằng thiếu thì không tính.

Con lừa gỡ rối giúp cả nhà, vì lừa chỉ kéo sáu viên hoặc không kéo. Bảy xe đi rồi mà vẫn còn nợ năm viên. Vậy phải có xe thứ tám. Tám xe chở $48$ viên, nợ trả xong, và thợ làm cầu đưa lại một viên.

$$-47=(-8)\cdot6+1$$

Số dư là $1$, chính là viên đá quay về. Nhưng sao thương lại là $-8$? Tuần trước xe cũng rời bãi ra cầu, mà thương là $+7$ kia mà. Dấu của thương không cho biết xe đi về phía nào. Nó cho biết con số gồm những gì. Đống đá $47$ viên gồm bảy chuyến $+6$ và $5$ viên. Món nợ $47$ viên gồm tám chuyến $-6$ và $1$ viên trả lại, mà $8\cdot(-6)=(-8)\cdot6$.

![Hình 3. Món nợ 47 viên. Tám xe chở dư một viên, và viên ấy quay về.](figs/03-vi.svg)

Có phải món nợ nào cũng có một tờ phiếu như thế? Không thể bắt đầu dãy ở $-47$ rồi bớt dần, vì khi ấy trong dãy chẳng có số nào không âm. Vậy trước hết ta trả vào từng xe đầy một:

$$-47,\ -41,\ -35,\ \dots,\ -11,\ -5,\ 1$$

Trả đủ nhiều xe thì con số không còn âm nữa. Nếu nó từ $6$ trở lên, ta lại bớt từng xe như trước. Vậy ở đây cũng có một tờ phiếu hợp lệ. Còn chứng minh rằng không có tờ thứ hai thì đâu có hỏi đến dấu. Định lý đúng với **mọi** số nguyên $a$.

Vì sao lần này số dư không phải là $5$? Nhìn trục số thì thấy ngay. Thương ứng với bội cuối cùng của $6$ chưa vượt quá số đã cho. Với $47$ thì đó là $42$, từ đấy đi sang phải $5$ bước. Với $-47$ thì đó là $-48$, từ đấy chỉ đi $1$ bước. Từ $47$ lên $48$ cũng chỉ mất $1$ bước. Sang bên kia số $0$, chính bước ấy thành bước đi từ $-48$ đến $-47$. Hai số dư $5$ và $1$ cộng lại vừa đầy một xe.

![Hình 4. Số dư là quãng đường tính từ bội của 6 gần nhất ở bên trái. Ở phía nào của số 0 cũng đo sang phải.](figs/04-vi.svg)

| Số | Thương | Số dư | Thử lại |
|---:|---:|---:|---|
| $47$ | $7$ | $5$ | $7\cdot6+5$ |
| $-47$ | $-8$ | $1$ | $(-8)\cdot6+1$ |
| $48$ | $8$ | $0$ | $8\cdot6+0$ |
| $-48$ | $-8$ | $0$ | $(-8)\cdot6+0$ |
| $4$ | $0$ | $4$ | $0\cdot6+4$ |
| $0$ | $0$ | $0$ | $0\cdot6+0$ |

Nếu hỏi máy tính thì phải cẩn thận. Đem $-47$ chia cho $6$, các ngôn ngữ C, Java và Go báo phần còn lại là $-5$, đúng như Oliver nói. Python thì báo $1$. Cả hai phiếu cộng lại đều đúng, nhưng theo hai quy ước khác nhau, và người lập trình phải biết mình đang cầm phiếu kiểu nào.

## Sáu ngăn kéo cho mọi số nguyên

Bây giờ, số nguyên nào chia cho $6$ cũng có đúng một số dư. Vậy có thể cất tất cả số nguyên vào sáu ngăn kéo, đánh số từ $0$ đến $5$. Không số nào bị bỏ ở ngoài, cũng không số nào nằm trong hai ngăn. Ngăn $0$ giữ những số mà $6$ chia hết, vì "số dư bằng $0$" với "đo vừa khít" là một.

![Hình 5. Sáu ngăn kéo. Mỗi số nguyên nằm trong đúng một ngăn, kể cả các số âm.](figs/05-vi.svg)

Với xe chở hai viên thì chỉ có hai ngăn. Một ngăn đựng các số $2k$, ngăn kia đựng các số $2k+1$. Đó là số chẵn và số lẻ. Ai cũng tin rằng mỗi số nguyên hoặc chẵn hoặc lẻ, và không số nào vừa chẵn vừa lẻ. Giờ thì niềm tin ấy đã có lý do: số dư lúc nào cũng có, chỉ có một, mà dưới $2$ thì chỉ có $0$ và $1$.

Mấy ngăn kéo còn làm được nhiều hơn. Khách muốn lát $47$ viên đá thành một hình vuông đặc, mỗi hàng có bao nhiêu viên thì có bấy nhiêu hàng. Có lát được không? Cứ xếp thử thì cũng xong. Nhưng ta hãy hỏi số dư. Xe chở hai viên không giúp được gì, vì $47$ dư $1$, mà hình vuông $25$ viên cũng dư $1$. Vậy ta thử xếp lên xe ba viên xem. Cạnh hình vuông dài $3k$, hoặc $3k+1$, hoặc $3k+2$ viên. Không có trường hợp thứ tư. Với cạnh $3k+1$, ta có

$$(3k+1)(3k+1)=9k^2+6k+1=3\,(3k^2+2k)+1.$$

Lấy $k=1$ thì được hình vuông cạnh $4$, và $16=3\cdot5+1$. Hai trường hợp kia tính tương tự:

| Cạnh | Số viên trong hình vuông | Số dư |
|---|---|---:|
| $3k$ | $3\,(3k^2)$ | $0$ |
| $3k+1$ | $3\,(3k^2+2k)+1$ | $1$ |
| $3k+2$ | $3\,(3k^2+4k+1)+1$ | $1$ |

Vậy một hình vuông lát bằng những viên nguyên vẹn chẳng bao giờ dư $2$ khi chia cho $3$. Mà $47=3\cdot15+2$. Số viên này không lát thành hình vuông được, và mọi số khác trong cùng ngăn cũng thế, dù có dài bao nhiêu chữ số. Ba trường hợp mà xử lý xong vô số hình vuông, là nhờ số nào cũng nằm ở một trong ba ngăn.

![Hình 6. Hình vuông cạnh 5 = 3 + 2. Bốn mảnh có 9, 6, 6 và 4 viên. Chỉ mảnh 4 viên mới để lẻ ra một.](figs/06-vi.svg)

Từ hôm đó, giáo sư chỉ nhận tờ phiếu nào có số viên còn lại không âm và bé hơn $6$. Sáng nào cũng có đúng một tờ như thế, ai viết cũng vậy.

## Con đường đã đi

![Hình 7. Định lý dựa vào hai lý do ở trên, còn những ngăn kéo dựa vào định lý.](figs/07-vi.svg)

Lúc trước, phần thừa là thứ khiến thước không vừa, xe không đầy. Giờ thì phần thừa là câu trả lời thứ hai của mỗi phép chia, và ta tính toán được với nó.

::: {.verse}
**Chiếc xe cuối cùng**

| Còn đầy được chuyến thì đi,
| Phần dư chưa đủ, nằm lì co ro.
| Dư mà đủ chuyến, xin cho
| Thêm xe chở nốt, khỏi lo để dành.
|
| Nợ thì cũng chở cho nhanh,
| Viên nào được trả lại thành số dư.
:::

Với cây thước và viên đá cũng làm được như thế. Đặt thước dọc viên đá, được bao nhiêu lần thì đặt bấy nhiêu lần. Mẩu còn lại ngắn hơn cây thước. Vậy mẩu ấy cũng có thể làm thước lắm chứ. Nhưng đem đo cái gì bây giờ?

## Bí mật toán học

> **Phép chia có dư (thuật toán chia).** Cho hai số nguyên $a$ và $b$ với $b>0$. Có đúng một cặp số nguyên $q$ và $r$ sao cho
>
> $$a=qb+r\qquad\text{và}\qquad 0\le r<b.$$
>
> $q$ là **thương**, $r$ là **số dư** khi chia $a$ cho $b$. Số dư còn được viết là $a\bmod b$.
>
> **Số dư bằng 0.** Với $b>0$: $b\mid a$ khi và chỉ khi $a\bmod b=0$.
>
> **Chẵn và lẻ.** Mỗi số nguyên có dạng $2k$ hoặc $2k+1$ với $k$ nguyên, và không số nào có cả hai dạng.
>
> Nếu $b$ âm thì định lý vẫn đúng, với $0\le r<\lvert b\rvert$.

Cách đọc các ký hiệu: $0\le r<b$ nghĩa là $r$ không nhỏ hơn $0$ và nhỏ hơn $b$, nên có $b$ số dư có thể gặp: $0,1,\dots,b-1$. Viết $47\bmod6=5$, đọc là "bốn mươi bảy mô-đun sáu bằng năm". Chứng minh có hai nửa, mỗi nửa mượn một điều của truyện 8.1. Có một cặp là nhờ số nhỏ nhất trong dãy, tức Điều 8. Khi $b$ âm, ta dùng xe chở $\lvert b\rvert$ viên rồi đổi dấu của thương: $47=7\cdot6+5=(-7)\cdot(-6)+5$. Không có cặp thứ hai là vì giữa $0$ và $b$ không có bội nào của $b$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $a=qb+r$ | Những xe đầy và chỗ đá nằm lại | Biến phép chia thành một đẳng thức |
| $0\le r<b$ | Dải màu | Chọn ra một tờ phiếu giữa nhiều tờ cộng đúng |
| Số âm | Tám xe đi, một viên quay về | Tính đúng số dư ở phía dưới $0$ |
| Ngăn kéo | Mỗi số nằm trong đúng một ngăn | Xét vài trường hợp là xong mọi số |

## Thử nghĩ xem

1. Chia $-100$ cho $7$ thì thương và số dư là bao nhiêu?
2. Có chương trình kiểm tra $n$ lẻ bằng cách hỏi: phần còn lại khi chia $n$ cho $2$ có bằng $1$ không? Ngôn ngữ dùng để viết chương trình là loại báo $-5$ cho $-47$ và $6$. Chương trình sai với những $n$ nào?
3. Khi chứng minh luôn có một tờ phiếu hợp lệ, ta dùng điều "xe chở được ít nhất một viên" ở chỗ nào?

::: {.answers}
**Lời giải.** 1. $-105=(-15)\cdot7$ là bội cuối cùng chưa vượt quá $-100$, và từ đó đi thêm $5$ bước. Vậy thương là $-15$, số dư là $5$. 2. Sai với các số lẻ âm. Với $-3$, ngôn ngữ ấy báo $-1$, mà $-1$ khác $1$, nên chương trình bảo "không lẻ". Nên hỏi phần còn lại có khác $0$ hay không. 3. Ở chỗ nói rằng thêm một xe thì số viên còn lại nhỏ đi. Nếu xe chở được $0$ viên thì chỗ đá còn lại vẫn y nguyên, và số nhỏ nhất chưa chắc đã ít hơn một xe.
:::

## Ghi chú lịch sử

**Tờ phiếu cho những năm trước 1970.** Năm 2010, Guido van Rossum, người làm ra ngôn ngữ Python, giải thích vì sao Python làm tròn thương xuống phía dưới, nên $-5$ chia $2$ được $-3$. Cũng phép chia ấy, ngôn ngữ C lại cắt về phía số 0. Một ví dụ của ông nói về thời gian. Nhiều máy tính đếm thời gian bằng số giây kể từ đầu năm 1970, và mỗi ngày có $86\,400$ giây. Lấy số giây ấy chia cho $86\,400$, số dư cho biết đang là mấy giờ trong ngày. Một thời điểm trước năm 1970 ứng với số âm. Dùng số dư không âm thì câu trả lời vẫn đúng. Dùng loại kia thì theo ông, kết quả là vô nghĩa.

*Nguồn: G. van Rossum, "Why Python's Integer Division Floors", The History of Python, 24 tháng 8 năm 2010.*

**Ngày cuối của một năm dài.** Ngày 31 tháng 12 năm 2008, hàng nghìn máy nghe nhạc cùng một loại đồng loạt ngừng chạy. Đó là những chiếc Zune đời đầu, bộ nhớ 30 gigabyte, của Microsoft. Hãng cho biết lỗi nằm ở đồng hồ bên trong máy, ở cách máy xử lý năm nhuận. Lời khuyên cho người dùng là để máy chạy cạn pin, sạc lại, rồi hôm sau bật lên. Bản tin không nói rõ hơn. Nhưng ta hiểu được vì sao năm nhuận dễ gây lỗi. Mỗi năm có $365$ hoặc $366$ ngày. Ai muốn từ số ngày đếm ra số năm trọn vẹn thì phải dùng hai cỡ xe, và trước mỗi chiếc xe phải biết sắp đến cỡ nào.

*Nguồn: BBC News, "Microsoft Zune affected by 'bug'", 31 tháng 12 năm 2008.*
