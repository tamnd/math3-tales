---
title: Cuốn sổ nợ
form: 2
quote: "Nó trả nợ bằng chính số cá mua chịu của tôi. Tôi thôi không nghĩ về chuyện ấy nữa."
by: "Cô chủ tiệm cá"
---

Tiệm cá trên con phố mới có một cuốn sổ, và trong sổ, chú mèo Euclid có hẳn một trang riêng. Sáng thứ Tư, trang ấy ghi hai con số. Dưới chữ *có* là số 2, dưới chữ *nợ* là số 5. Trong lúc bà đốc công đang đọc, cô chủ tiệm đưa cho Euclid thêm một con cá và ghi nợ. Bây giờ trang sổ là 3 và 6.

Bà đốc công muốn có một con số cho chú mèo, vì trên bãi đất của bà, tài khoản nào cũng phải có một ngôi nhà. Con phố thì Oliver thuộc rồi. Cậu bắt đầu ở nhà số $2$, lùi hai cửa, và lại đứng ở nhà số $0$, một chân giơ ra khoảng không phía sau.

Vậy là con phố không có nhà cho chú mèo này, thế mà hai con số của chính con phố lại tả được chú rất rõ. Có thể dựng một loại số mới từ hai con số cũ không?

## Hai trang sổ, một tài khoản

Trong ngày thứ Tư ấy, trang sổ của chú mèo đã đi qua những con số sau.

| Chuyện xảy ra | có | nợ |
|---|---:|---:|
| buổi sáng | 2 | 5 |
| một con cá, ghi nợ | 3 | 6 |
| thêm năm con nữa, ghi nợ | 8 | 11 |
| Euclid đem tám con cá ra trả | 0 | 3 |

Mua chịu một con cá thì đĩa đầy hơn và nợ cũng nhiều hơn. Chú mèo không giàu lên, cũng không nghèo đi. (Trong truyện này không ai ăn cá. Con cá bị ăn thì mất khỏi cột bên trái, còn nợ thì vẫn nguyên.) Nếu chú đem trả lại con cá thì cũng chẳng có gì thay đổi. Vậy cả bốn dòng là cùng một tài khoản, viết theo bốn cách.

Rồi từ trong sổ rơi ra một trang rời. Trên đó ghi *có 4, nợ 7*, mà không ghi tên ai. Có phải vẫn tài khoản ấy không? Oliver định lấy $5$ bớt đi $2$, lấy $7$ bớt đi $4$. Nhưng trên bãi đất này chưa ai dựng ra "bớt đi" cả. Mới chỉ có phép cộng.

Cô bé Alice tìm được cách chỉ dùng phép cộng. Hai trang sổ rất dễ so sánh nếu chúng nợ bằng nhau. Thế là cô cho trang thứ nhất mua chịu thêm 7 con, trang thứ hai mua chịu thêm 5 con. Làm thế thì không tài khoản nào thay đổi.

![Hình 1. Bây giờ cả hai trang đều nợ 12. Chỉ cần nhìn xem mỗi bên có bao nhiêu, và cả hai đều có 9.](figs/01-vi.svg)

Cả hai trang giờ đều ghi 9 và 12, nên hai tài khoản là một. Trên giấy, tất cả chỉ còn lại một dòng: $2+7=5+4$. Ta cộng theo đường chéo. Trang *có* $a$, *nợ* $b$ được viết là $(a,b)$, và phép thử là thế này:

> $(a,b)$ và $(c,d)$ là cùng một tài khoản nếu $a+d=b+c$.

![Hình 2. Hai tổng chéo. Nếu chúng bằng nhau thì hai trang sổ là một tài khoản.](figs/02-vi.svg)

## Con chó có nhiều cá hơn

Con chó mà bác đưa thư cứ gặp hoài cũng có một trang: *có 4, nợ 9*. Oliver đem so với trang của chú mèo, $(2,5)$. Con chó có bốn con cá, chú mèo có hai. Vậy con chó khá giả hơn, cậu nói, và nói to đủ cho con chó nghe thấy.

Cậu mới nhìn có nửa trang sổ. Hãy lại đưa cả hai về cùng một món nợ, chú mèo mua chịu thêm 9 con, con chó mua chịu thêm 5 con:

| | Trên trang sổ | Sau khi mua chịu thêm |
|---|---|---|
| Chú mèo | có 2, nợ 5 | có $2+9=11$, nợ $14$ |
| Con chó | có 4, nợ 9 | có $4+5=9$, nợ $14$ |

Cùng nợ như nhau, chú mèo có nhiều hơn hai con cá. Chú khá giả hơn, dù đĩa của chú vơi hơn. Thứ tự cũng nhìn vào hai tổng chéo: $(a,b)$ không vượt quá $(c,d)$ nếu $a+d\le b+c$.

## Con số là cả hàng chấm

Alice đánh dấu các trang sổ thành những chấm trên giấy kẻ ô: *có* thì sang phải, *nợ* thì lên trên. Các trang của chú mèo nằm trên một đường xiên. Mua chịu một con cá là sang phải một bước và lên trên một bước.

![Hình 3. Mỗi chấm là một trang sổ. Các chấm trên cùng một đường xiên là một tài khoản. Đường màu cam là của chú mèo. Trên đường màu đen, có bao nhiêu thì nợ bấy nhiêu. Trên đường màu xanh, có nhiều hơn nợ hai con.](figs/03-vi.svg)

Trước khi được phép nói "cùng một tài khoản", ta phải hỏi ba câu của Chương 6. Trang nào cũng cùng tài khoản với chính trang đó chứ? Có, vì $a+b=b+a$. Nếu trang thứ nhất cùng tài khoản với trang thứ hai, thì trang thứ hai có cùng tài khoản với trang thứ nhất không? Có, vì ta vẫn so sánh hai tổng chéo ấy. Và điều này có truyền đi được không (ở trường gọi là tính bắc cầu)? Lấy $(2,5)$, $(4,7)$ và $(0,3)$. Ta biết $2+7=5+4$, vì $(2,5)$ và $(4,7)$ cùng một tài khoản. Ta biết $4+3=7+0$, vì $(4,7)$ và $(0,3)$ cùng một tài khoản. Cộng hai dòng lại:

$$2+7+4+3=5+4+7+0.$$

Cả hai vế đều có một số $7$ và một số $4$. Truyện 11.2 đã chỉ ra rằng ta được phép giản ước chúng, và còn lại $2+3=5+0$. Vậy $(2,5)$ và $(0,3)$ cũng là cùng một tài khoản. Với các chữ, mọi việc diễn ra y như thế.

Ở Chương 6, ba câu trả lời "có" như thế đã chia cả một thị trấn thành từng nhóm, mỗi người thuộc đúng một nhóm. Ở đây chúng chia các trang sổ, và mỗi nhóm như vậy gọi là một **lớp**. Thế là không ai phải chọn xem trang nào mới là trang đúng của chú mèo. **Con số là cả lớp, là cả hàng chấm trên đường xiên.** Ta viết $[(2,5)]$ cho lớp có chứa trang $(2,5)$. Số được làm ra theo cách này là một **số nguyên**.

Nhưng được thế thì phải giữ một điều. Khi hỏi một lớp, trang nào của lớp cũng phải cho cùng một câu trả lời. "Trên trang có tất cả bao nhiêu con cá?" là một câu hỏi tồi. Trang $(2,5)$ đáp 7, trang $(4,7)$ đáp 11. Bản thân tài khoản thì không có con số nào như vậy.

## Hai trang gộp làm một

Buổi chiều, bác thợ sơn của con phố ghé vào. Trang của bác ghi *có 6, nợ 2*, và bác muốn biết nếu gộp trang của bác với trang của chú mèo thì gộp lại còn dư hay còn nợ. Cô chủ tiệm cộng phần có với phần có, phần nợ với phần nợ.

$$(2,5)+(6,2)=(2+6,\ 5+2)=(8,7)$$

Giáo sư Abel chỉ hỏi một câu. Hai bên có thể chìa ra những trang khác của cùng hai tài khoản ấy. Khi đó kết quả có còn là tài khoản này không?

Họ thử với $(0,3)$ cho chú mèo và $(4,0)$ cho bác thợ sơn. Tổng là $(4,3)$, và $8+3=7+4$. Vẫn là nó.

![Hình 4. Những trang khác của cùng hai tài khoản ấy. Hai tổng là hai trang khác nhau, nhưng vẫn là một tài khoản.](figs/04-vi.svg)

Một trường hợp chưa phải là chứng minh, nhưng lý do ở ngay gần. Hai trang của cùng một tài khoản chỉ khác nhau ở mấy con cá mua chịu (phần bí mật bên dưới nói vì sao). Nếu một trong hai trang được thêm một con cá ở cả hai cột, thì tổng cũng được thêm một con cá ở cả hai cột. Vậy tổng vẫn ở trên đường xiên của mình. Từ giờ ta được phép cộng cả lớp với cả lớp.

Lật ngược một trang sổ thì *có* và *nợ* đổi chỗ cho nhau. Trang $(5,2)$ là tài khoản **đối** của $(2,5)$. Gộp lại, chúng thành $(7,7)$, cùng một tài khoản với $(0,0)$: không có gì cả.

Những con số cũ vẫn còn nguyên. Ai có $3$ mà không nợ gì thì có trang $(3,0)$, và $(2,0)+(3,0)=(5,0)$ chính là $2+3=5$ ngày trước. Vì thế ta viết $3$ cho tài khoản của $(3,0)$, và viết $-3$, đọc là "âm ba", cho tài khoản đối, tức là tài khoản của $(0,3)$. Đó là con số của chú mèo.

![Hình 5. Bây giờ con phố chạy tiếp ra sau nhà số 0. Dưới mỗi nhà là một trang sổ của tài khoản ấy.](figs/05-vi.svg)

Và cái bước vào khoảng không cũng được phép rồi. Tài khoản nào thêm $5$ thì thành $2$? Đó là $-3$, vì $(0,3)+(5,0)=(5,3)$, và đây là tài khoản của $(2,0)$. Ta viết $2-5=-3$. Bớt đi $5$ nghĩa là cộng với số đối của $5$.

::: {.verse}
**Trang sổ của chú mèo**

| Đĩa hai con cá, nợ năm,
| Lấy thêm con nữa, chăm chăm ngồi canh.
| Sổ ghi ba, sáu, rành rành,
| Đếm xuôi đếm ngược, vẫn thành thiếu ba.
|
| Thêm năm con nữa mang ra,
| Tám và mười một, thiếu ba vẫn còn.
| Trả luôn tám chú cá ngon,
| Đĩa trơ, sổ vẫn ghi còn nợ ba.
|
| Mèo ta chẳng khóc, chẳng la,
| Cuộn tròn một cục, thế là ngủ say.
:::

## Hai tờ giấy nợ bị xé

Buổi tối, cô chủ tiệm phát hiện một chỗ nhầm trên trang của con chó. Có hai tờ giấy nợ, mỗi tờ ba con cá, vốn là của người khác. Cô xé cả hai. Con chó vừa bị lấy mất một thứ, và Oliver thấy thương nó.

Cậu không cần phải thương. Tờ giấy nợ chỉ có nợ, không kèm con cá nào, nên một tờ ba con là trang $(0,3)$. Lấy nó đi nghĩa là cộng thêm trang đối của nó, $(3,0)$. Cô chủ tiệm làm thế hai lần, nên tài khoản của con chó được cộng thêm $(3,0)+(3,0)=(6,0)$, tức là khá hơn sáu con cá.

Chuyện này thì dính gì đến phép nhân? Trên bãi đất chưa ai nói phép nhân với những con số mới nghĩa là gì, nên họ được quyền quyết định. Họ thỏa thuận: $2$ lần một trang là cộng thêm trang ấy hai lần, còn $-2$ lần một trang là lấy trang ấy đi hai lần. Vậy hai tờ giấy bị xé viết thành

$$(-2)\cdot(-3)=6.$$

![Hình 6. Trang sổ của con chó. Hai tờ giấy nợ ba con bị xé, nên thay vì nợ 9 thì chỉ còn nợ 3. Với tài khoản, việc này cũng như có thêm sáu con cá.](figs/06-vi.svg)

Cũng thỏa thuận ấy cho ta tích của hai trang bất kỳ. Trang $(a,b)$ nhân với trang $(c,d)$ nghĩa là: cộng trang thứ hai $a$ lần, rồi lấy nó đi $b$ lần, tức là lật ngược nó và cộng $b$ lần. Ta được $(ac,ad)$ và $(bd,bc)$, gộp lại là

$$(a,b)\cdot(c,d)=(ac+bd,\ ad+bc).$$

Còn nếu ta chìa ra những trang khác thì sao? Với $-2$ hãy lấy $(1,3)$, với $-3$ hãy lấy $(2,5)$. Ta được $1\cdot2+3\cdot5=17$ và $1\cdot5+3\cdot2=11$. Trang $(17,11)$ là tài khoản của $(6,0)$, vì $17+0=11+6$. Lý do lần này cũng ngắn. Thêm một con cá vào cả hai cột của $(a,b)$ thì trang thứ hai được cộng thêm một lần xuôi và một lần ngược, tức là cộng thêm $(c+d,\ d+c)$. Trang ấy là tài khoản $0$. Với trang thứ hai, mọi việc cũng như vậy.

## Con đường đã đi

![Hình 7. Cái gì dựa trên cái gì. Những con số mới dựa trên các cặp số cũ, trên hai tổng chéo và trên việc giản ước của truyện 11.2.](figs/07-vi.svg)

Bác thợ sơn làm một tấm biển ghi $-3$, và ngay tối hôm đó Euclid dọn vào ở. Chú xoay ba vòng trên tấm thảm chùi chân, và nhìn thì có vẻ chú hài lòng với một ngôi nhà nằm sau nhà số $0$.

Cuối phố, mấy người thợ đang đặt ray cho xe điện. Ở đó đã dựng sẵn một tấm biển: *Một chuyến, một đồng. Trẻ em nửa vé.* Oliver nhìn đồng xu trong tay, rồi nhìn dọc con phố, trước hết sang phải, rồi sang trái. Nhà nào là một nửa của $1$?

## Bí mật toán học

> Với các cặp số tự nhiên, cho $(a,b)\sim(c,d)$ nghĩa là $a+d=b+c$. Đây là một quan hệ tương đương. Các lớp tương đương $[(a,b)]$ là các **số nguyên**, và tập tất cả các số nguyên là $\mathbb Z$. Câu trả lời của
>
> $[(a,b)]+[(c,d)]=[(a+c,\ b+d)]$ và $[(a,b)]\cdot[(c,d)]=[(ac+bd,\ ad+bc)]$
>
> không phụ thuộc vào cặp mà ta chìa ra. Ta nói hai phép tính ấy **xác định tốt**.
>
> Số đối của $[(a,b)]$ là $[(b,a)]$. Với mọi số nguyên $x$ và $y$, có đúng một số nguyên $z$ sao cho $z+y=x$, và đó là $x-y=x+(-y)$.
>
> **Thứ tự.** $[(a,b)]\le[(c,d)]$ nghĩa là $a+d\le b+c$. Điều này cũng không phụ thuộc vào các cặp được chọn.
>
> Mỗi số nguyên là $m=[(m,0)]$ hoặc $-m=[(0,m)]$ với một số tự nhiên $m$, và chỉ có $0$ là cả hai.

Cách đọc các ký hiệu: $(a,b)$ là một cặp có thứ tự, số nào đứng trước là chuyện quan trọng. Dấu $\sim$ đọc là "cùng một tài khoản với", và $[(a,b)]$ đọc là "lớp của cặp ấy". Chữ $\mathbb Z$ lấy từ tiếng Đức "Zahlen", nghĩa là "các con số".

Vì sao hai trang của cùng một tài khoản chỉ khác nhau ở mấy con cá mua chịu? Cho $a+d=b+c$, và cho $c$ là số lớn hơn, tức là $c=a+k$. Khi đó $a+d=b+a+k$, rồi ta giản ước $a$. Còn lại $d=b+k$. Vậy trang thứ hai là $(a+k,b+k)$. Muốn có dòng cuối trong khung, hãy trả lại từng con cá, mỗi lần bớt một ở cả hai cột, cho tới khi một cột còn $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một cặp số là một tài khoản | Có 2, nợ 5 | Nói về nợ bằng những con số cũ |
| Hai tổng chéo | $2+7=5+4$ | So sánh mà không cần "bớt đi" |
| Lớp | Một hàng chấm nằm xiên | Làm một con số từ nhiều trang |
| Xác định tốt | Trang khác, vẫn đường xiên ấy | Được phép tính với các lớp |
| Số đối | Trang sổ lật ngược | Bớt đi bằng cách cộng vào |
| Nợ nhân nợ | Hai tờ giấy nợ bị xé | Hiểu vì sao kết quả lớn hơn $0$ |

## Thử nghĩ xem

1. Trong các trang $(3,8)$, $(8,3)$, $(10,15)$ và $(0,5)$, những trang nào là cùng một tài khoản?
2. Tính $(1,4)\cdot(5,2)$ theo quy tắc cho các trang sổ. Đó là số nguyên nào?
3. Có người hỏi số lớn hơn trong hai số trên trang là số nào. Với một tài khoản, đó có phải là câu hỏi tốt không?

::: {.answers}
**Lời giải.** 1. $(3,8)$, $(10,15)$ và $(0,5)$ là cùng một tài khoản, $-5$. Các tổng chéo là $3+15=8+10$ và $3+5=8+0$. Trang $(8,3)$ là tài khoản đối, $5$. 2. $1\cdot5+4\cdot2=13$ và $1\cdot2+4\cdot5=22$. Trang $(13,22)$ là số nguyên $-9$, và thế là khớp, vì $(-3)\cdot3=-9$. 3. Không. Trang $(2,5)$ và trang $(4,7)$ là một tài khoản, mà trang đầu đáp $5$, trang sau đáp $7$.
:::

## Ghi chú lịch sử

**Vô nghĩa hoặc tiếng lóng.** Francis Maseres, sinh năm 1731, là luật sư ở London, có mấy năm làm Tổng chưởng lý ở Quebec. Ông đi lại với chiếc mũ ba góc, bộ tóc giả và tay áo diềm đăng ten, và ông không chịu nhận con số nào nhỏ hơn số $0$. Năm 1758 ông cho in một cuốn sách bàn về cách dùng dấu trừ trong đại số. Ông viết rằng nếu ai nói tích của $-5$ với $-5$ bằng $+25$, thì hoặc câu ấy chỉ muốn nói $5\cdot5=25$, hoặc nó chỉ là lời vô nghĩa, một thứ tiếng lóng không ai hiểu nổi. Sách của ông có ảnh hưởng tới việc dạy đại số ở Anh trong mấy chục năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Francis Maseres", MacTutor History of Mathematics, Đại học St Andrews.*
