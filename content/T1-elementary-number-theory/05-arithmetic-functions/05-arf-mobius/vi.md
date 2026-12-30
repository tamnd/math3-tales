---
title: Cộng, trừ, không gì cả
form: 2
quote: "Tôi cứ thế đi thẳng qua thôi. Muốn tôi đi vòng thì phải viết rõ ra trên trang giấy chứ."
by: "Con mèo, nói về trang 6"
---

Sáng hôm sau, câu trả lời bước vào phòng bằng bốn cái chân tím. Đêm qua, con mèo của phòng hồ sơ ngủ trên hộp mực dấu ở quầy thứ năm. Rồi mèo ta dậy, vươn vai, và thong thả đi ngang qua một quyển sổ đang mở trên bàn.

Bà trưởng phòng hoảng đến mức đôi dép nỉ cũng phải kêu lên một tiếng. Đó không phải là một trong những quyển sổ cũ. Người bán hạt ở xứ Đồi Chuông đã đặt làm quyển này, và trưa nay sẽ đến lấy.

![Hình 1. Quyển sổ của người bán hạt vào buổi sáng. Con mèo chẳng thấy có gì sai.](figs/01-vi.svg)

Người bán hạt xâu những hạt xanh và hạt cam thành chuỗi. Chuỗi sáu hạt đắt gấp đôi chuỗi ba hạt. Nhưng ai mua phải chuỗi xanh, xanh, cam, xanh, xanh, cam thì đã bị lừa. Đó chỉ là xanh, xanh, cam, lặp lại hai lần. Người bán hạt gọi một chuỗi là chuỗi thật nếu nó không phải do một chuỗi ngắn hơn lặp lại vài lần mà thành. Trang $n$ trong sổ của ông ghi có bao nhiêu chuỗi thật với $n$ hạt.

| Trang | Mọi chuỗi | Chuỗi thật |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 2 |
| 3 | 8 | 6 |
| 4 | 16 | 12 |
| 5 | 32 | 30 |
| 6 | 64 | một dấu chân |

Các số ở cột giữa thì chẳng cần sổ cũng có. Mỗi hạt có hai màu để chọn, nên với sáu hạt có $2\cdot2\cdot2\cdot2\cdot2\cdot2=2^6=64$ chuỗi. Nhưng trong số đó có bao nhiêu chuỗi thật?

## Bớt quá tay

Oliver tin chắc chuyện này chỉ mất một phút. Lấy 64 chuỗi, bỏ đi những chuỗi không thật. Có những chuỗi là một chuỗi ba hạt lặp lại hai lần. Chuỗi ba hạt có 8 loại, vậy bỏ 8. Những chuỗi còn lại là một chuỗi hai hạt lặp lại ba lần, vậy bỏ thêm 4. Còn 52.

Cho chắc ăn, Alice viết hẳn tám chuỗi và bốn chuỗi ấy ra. Chuỗi toàn hạt xanh nằm trong danh sách thứ nhất. Nó cũng nằm trong danh sách thứ hai.

![Hình 2. Các chuỗi sáu hạt không thật. Hai chuỗi một màu nằm trong cả hai vòng.](figs/02-vi.svg)

Xanh, xanh, xanh, hai lần, cũng chính là xanh, xanh, ba lần. Hai chuỗi một màu đã bị bỏ mỗi chuỗi hai lần. Phải trả lại chúng một lần:

$$64-8-4+2=54$$

::: {.verse}
**Lời chuỗi toàn xanh**

| Chuỗi xanh than thở nỗi mình:
|     "Hai lần bị xóa, bất bình biết bao!
| Nhóm ba có mặt tôi vào,
|     Nhóm hai cũng thấy tôi chào, lạ chưa!
| Gạch tôi một bận là vừa,
|     Gạch thêm lượt nữa, tôi thưa kiện người.
| Trả tôi dấu cộng, xin mời,
|     Mực màu tím đóng, thế thời là xong."
:::

Liệu còn chuỗi nào khác nằm trong cả hai danh sách không? Hãy nối hai đầu chuỗi thành vòng. Nếu chuỗi gồm các nhóm ba thì xoay vòng đi ba hạt, trông vẫn như cũ. Nếu chuỗi gồm các nhóm hai thì xoay đi hai hạt, trông vẫn như cũ. Vậy hãy xoay tới ba hạt rồi xoay lui hai hạt. Vòng đã nhích đi một hạt mà trông vẫn như cũ, nên hạt nào cũng cùng màu với hạt bên cạnh.

Giờ thì có thể viết 54 đè lên dấu chân mèo. Nhưng Alice đang nhìn các dấu. Số 64 mang dấu cộng, 8 dấu trừ, 4 dấu trừ, 2 dấu cộng. Cô bé đi lấy mẩu giấy kẹp sách hôm qua: 1, $-1$, $-1$, 0, $-1$, 1. Vừa lúc ấy, cô thư ký quầy thứ năm đi ngang qua với ba con dấu, còn ướt mực tím.

## Con dấu của quầy thứ năm

Ta còn nhớ quy tắc của cô. Va li có hai khối giống nhau thì đóng dấu không gì cả, tức là $0$. Nếu các khối đều khác nhau thì cô đếm chúng: chẵn thì cộng, lẻ thì trừ. Vậy 1 được dấu cộng, 2 và 3 dấu trừ, 4 không gì cả, 5 dấu trừ, còn 6 có hai khối 2 và 3 nên được dấu cộng. Đúng y mẩu giấy kẹp sách. Xem ra quyển sổ gỡ hôm qua chính là $\mu$.

Sáu trang thì chưa chứng minh được gì. Quyển sổ gỡ phải làm được việc gì nhỉ? Cộng các giá trị của quyển ấy tại mọi ước của $n$, tổng phải bằng 1 khi $n=1$ và bằng $0$ với mọi số khác. Vậy cần chỉ ra rằng con dấu của mọi túi xếp từ một va li thì khử hết lẫn nhau. Nghe cũng lạ. Vì sao số dấu cộng lúc nào cũng phải bằng số dấu trừ?

Alice xếp các túi của 30. Trong va li có 2, 3 và 5. Hàng trên cô đặt những túi không có khối 2: 1, 3, 5, 15. Dưới mỗi túi, cô đặt chính túi ấy sau khi bỏ thêm khối 2 vào.

![Hình 3. Các túi của 30 đứng thành cặp. Túi dưới nhiều hơn một khối, nên mang con dấu ngược lại.](figs/03-vi.svg)

Thêm một khối thì chẵn hóa lẻ, lẻ hóa chẵn. Vì thế cặp nào cũng có một dấu cộng và một dấu trừ, và chẳng còn lại gì. Điều này không riêng gì cho số 30. Số nào lớn hơn 1 cũng có ít nhất một số nguyên tố trong va li. Hãy chọn một số nguyên tố ấy, rồi ghép mỗi túi không có nó với túi được bỏ thêm nó vào. Còn những túi có khối giống nhau, như túi 4 và túi 12 trong va li của 12 thì sao? Chúng nhận $0$, chẳng cần ai bắt cặp. Chỉ riêng số 1 là không có khối nào để ghép. Số 1 có đúng một túi, túi rỗng, với một dấu cộng mà không ai khử.

$$\sum_{d\mid n}\mu(d)=\begin{cases}1&\text{khi }n=1\\0&\text{khi }n>1\end{cases}$$

Nói cách khác, $\mu*1=\varepsilon$. Bấy lâu nay cô thư ký vẫn viết quyển sổ gỡ, hết trang này đến trang khác, mà cứ ngỡ mình ghi nhật ký vui buồn.

## Từ tổng trở về quyển sổ cũ

Bây giờ thì rõ các con dấu dùng để làm gì. Giả sử có người ghi vào trang $n$ của quyển $g$ tổng của mọi $f(d)$, với $d$ là ước của $n$. Đó là $g=f*1$. Đem trộn $g$ với các con dấu thì các số 1 biến mất, và còn lại $f$:

$$f(n)=\sum_{d\mid n}\mu(d)\cdot g\!\left(\frac nd\right)$$

Đó là **công thức nghịch đảo Möbius**. Nói bằng lời: ở trang $n$, hãy đi qua từng ước $d$, mỗi lần mở quyển $g$ ở trang của số cùng cặp $n/d$, rồi để con dấu của $d$ quyết định con số ấy được cộng vào, trừ đi, hay bỏ qua.

Với các chuỗi hạt thì như sau. Chuỗi nào cũng là một chuỗi thật, viết một lần hoặc lặp lại nhiều lần, và độ dài của chuỗi thật ấy là ước của $n$. Vậy 64 chuỗi sáu hạt gồm các chuỗi thật có độ dài 1, 2, 3 và 6 gộp lại: $2+2+6+54$. Quyển ghi mọi chuỗi chính là quyển ghi tổng, và quyển ấy thì mèo có giẫm cũng không hỏng được, vì trang $n$ ghi $2^n$. Các ước 1, 2, 3 và 6 mang dấu cộng, trừ, trừ và cộng, còn số cùng cặp là 6, 3, 2 và 1. Ta được $2^6-2^3-2^2+2^1$, đúng phép tính của Alice, có cả hai chuỗi một màu được trả lại.

Sau này mèo có đi qua quyển nào nữa thì cũng viết lại được. Riêng trang 12 chỉ cần bốn trang của quyển ghi tổng. Hai ước 4 và 12 có hai khối giống nhau nên không tham gia.

| Quyển ghi tổng $g$ | Trang 12 với con dấu: $g(12)-g(6)-g(4)+g(2)$ | Quyển $f$ trở về |
|---|---|---|
| $\sigma$, tổng các ước | $28-12-7+3=12$ | $\mathrm{id}$, chính số ấy |
| $\tau$, số các ước | $6-4-3+2=1$ | $1$ |
| $\mathrm{id}$, chính số ấy | $12-6-4+2=4$ | $\varphi$, số các số lạ |
| $2^n$, mọi chuỗi | $4096-64-16+4=4020$ | các chuỗi thật |
| $\log$ | $\log12-\log6-\log4+\log2=0$ | $\Lambda$, chỉ một loại số nguyên tố |

## Những số lạ trở về

Hàng thứ ba đáng được nhìn lại. Đếm số lạ của mọi ước của $n$ rồi cộng lại thì được $n$, thế nên đáp số của quầy thứ ba nằm sẵn trong quyển sổ tầm thường nhất, quyển mà trang $n$ ghi $n$. Và các con dấu lôi được chúng ra. Nhìn những ngọn đèn thì thấy việc ấy diễn ra thế nào.

![Hình 4. Các đèn từ 1 đến 12. Đèn mang bội của 2 bị tắt, rồi đến đèn mang bội của 3. Đèn 6 và đèn 12 bị tắt hai lần, nên trong phép tính phải trả lại 2. Còn sáng bốn đèn, là bốn số lạ với 12.](figs/04-vi.svg)

Sáu đèn tắt vì số 2, bốn đèn tắt vì số 3. Đèn 6 và đèn 12 bị kể ở cả hai bên, nên phải trả lại 2. Vẫn là chuyện chuỗi toàn xanh, chỉ thay chiếc áo khác. Cũng có thể viết thành một tích. Một nửa số đèn qua được số 2, và hai phần ba trong số ấy qua được số 3:

$$\varphi(12)=12\cdot\left(1-\tfrac12\right)\cdot\left(1-\tfrac13\right)=4$$

Nhân các dấu ngoặc ra thì được $12-6-4+2$. Vậy tích này và các con dấu nói cùng một điều. Với 1000, có hai số nguyên tố 2 và 5, ta được $1000\cdot\frac12\cdot\frac45=400$ số lạ, mà chẳng ai phải ngó đến một nghìn ngọn đèn.

## Những chiếc vòng

Đến trưa, người bán hạt tới. Ông hài lòng với con số 54, nhưng ông còn bán cả vòng. Ông nối hai đầu một chuỗi lại, và thế là không ai còn thấy nó bắt đầu từ đâu. Có bao nhiêu vòng thật với sáu hạt? Người ta muốn nói ngay: 64 chuỗi, sáu chỗ bắt đầu, vậy là $64:6$. Được 10, dư 4, mà vòng dư thì khó bán.

![Hình 5. Một chiếc vòng thật, cắt ra ở sáu chỗ. Ta được sáu chuỗi khác nhau.](figs/05-vi.svg)

Một chiếc vòng thật có thể cắt ra ở sáu chỗ, và sáu chuỗi thu được đều khác nhau. Nếu có hai chuỗi giống nhau thì khi xoay vòng đi chưa đủ sáu hạt, trông đã như cũ. Khi ấy vòng gồm những đoạn bằng nhau, và không phải vòng thật. Vì vậy 54 chuỗi thật nằm thành từng nhóm đúng sáu chuỗi, và có $54:6=9$ chiếc vòng. Các chuỗi không thật thì không cho nhóm đủ sáu. Vòng toàn hạt xanh cắt chỗ nào cũng ra cùng một chuỗi. Vì thế mà phép chia $64:6$ bị hỏng.

![Hình 6. Chín chiếc vòng thật với sáu hạt.](figs/06-vi.svg)

Trong chuyện này có một món quà. Số chuỗi thật với $n$ hạt luôn chia hết cho $n$, dùng bao nhiêu màu cũng vậy. Nếu $n$ là số nguyên tố $p$ thì chỉ các chuỗi một màu là không thật. Với $a$ màu thì có $a$ chuỗi như thế. Vậy $a^p-a$ chia hết cho $p$ với mọi số nguyên tố $p$. Đó là định lý Fermat nhỏ, thứ mà người ta dùng để thử xem một số lớn có thể là số nguyên tố hay không, còn ở đây thì được bán kèm với hạt. Với $p=7$ và hai màu, $128-2=126=7\cdot18$. Số 4 không phải số nguyên tố, và $16-2=14$ không chia hết cho 4, vì xanh, cam, xanh, cam cũng là chuỗi không thật.

Con số ấy còn xuất hiện ở nơi chẳng ai nghĩ đến chuyện tìm hạt. Có những đa thức mà hệ số chỉ là 0 và 1, với $1+1=0$. Có đa thức tách được thành nhân tử, như các con số, có đa thức thì không. Ở bậc 4 có 3 đa thức không tách được, đúng bằng số vòng thật bốn hạt. Bậc nào hai con số cũng bằng nhau. Một định lý về các đa thức này cho chúng cùng một tổng theo các ước như các chuỗi hạt, mà cùng tổng thì khi gỡ ra cũng được cùng một quyển sổ.

## Một trăm con dấu

Cô thư ký quầy thứ năm há miệng nghe từ đầu đến giờ. Cô lấy ra bản ghi một trăm vị khách đầu tiên.

![Hình 7. Con dấu của các số từ 1 đến 100, xếp theo từng hàng. Dấu cộng 31 lần, dấu trừ 30 lần, không gì cả 39 lần.](figs/07-vi.svg)

Chẳng thấy quy luật nào ở đây, dù cộng theo các ước của từng số thì khớp đẹp đến thế. Nếu cộng các con dấu từ 1 trở đi, theo thứ tự khách bước vào, thì cho đến 100, tổng ấy chỉ nằm từ $-4$ đến 2. Về sau tổng ấy có thể đi xa số 0 đến đâu là một trong những câu hỏi lớn về các số nguyên tố. Từng có người tin là mình biết. Chuyện của ông nằm ở cuối bài.

## Con đường đã đi

![Hình 8. Từ dấu chân mèo ở trang 6 đến quyển sổ của các số lạ.](figs/08-vi.svg)

Trang giấy có dấu chân không bị vứt đi. Người ta treo nó phía trên quầy thứ năm, và khi bà trưởng phòng đi ăn trưa, cô thư ký ngồi dưới đó mà hát:

::: {.verse}
**Bài ca quầy số năm**

| Một khối thì dấu trừ,
| Hai khối khác thì cộng.
| Hai khối mà giống nhau
| Thì ô này để trống.
|
| Túi vào từng đôi một,
| Chỉ khác nhau khối này.
| Cộng một rồi trừ một,
| Ra cửa vẫn trắng tay.
|
| Riêng số Một đi vào
| Với túi nhẹ như không,
| Được dấu cộng, vui lắm,
| Chẳng ai đến trừ cùng.
:::

Bà trưởng phòng thì đâm ra tư lự. Nếu một con mèo làm hỏng được một quyển sổ thì cho chắc chắn, phải viết lại mọi quyển, mỗi quyển một trăm trang. Muốn viết trang $n$ thì mỗi ước của $n$ cần một con dấu, kể cả con dấu không gì cả. Bà nhìn hộp mực dấu, vừa bé vừa dính đầy lông mèo. Cả năm thì cần bao nhiêu mực tím đây?

## Bí mật toán học

> **Tổng các con dấu.** $\sum_{d\mid n}\mu(d)=1$ khi $n=1$ và $=0$ khi $n>1$. Viết gọn: $\mu*1=\varepsilon$.
>
> **Định lý (công thức nghịch đảo Möbius).** Với hai hàm số học $f$ và $g$,
>
> $$g(n)=\sum_{d\mid n}f(d)\ \text{ với mọi }n$$
>
> khi và chỉ khi
>
> $$f(n)=\sum_{d\mid n}\mu(d)\,g(n/d)\ \text{ với mọi }n.$$
>
> **Số các số lạ.** $\varphi(n)=\sum_{d\mid n}\mu(d)\,\frac nd=n\prod_{p\mid n}\left(1-\frac1p\right)$.
>
> **Chuỗi hạt.** Với $a$ màu có $P_a(n)=\sum_{d\mid n}\mu(d)\,a^{n/d}$ chuỗi **nguyên thủy** độ dài $n$. Số $P_a(n)$ chia hết cho $n$, và có $P_a(n)/n$ vòng nguyên thủy.

Cách đọc: $\sum_{d\mid n}$ là cộng qua mọi ước $d$ của $n$, còn $\prod_{p\mid n}$ là nhân qua mọi số nguyên tố $p$ chia hết $n$, mỗi số một lần. "Nguyên thủy" là chữ trong sách cho "chuỗi thật". Chứng minh định lý thì mỗi chiều một dòng: nếu $g=f*1$ thì $g*\mu=f*(1*\mu)=f*\varepsilon=f$, và nếu $f=g*\mu$ thì $f*1=g*(\mu*1)=g$. Định lý cần biết tổng tại mọi ước của $n$. Chỉ một trang của $g$ thì chưa đủ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mu*1=\varepsilon$ | Túi đứng thành cặp, có và không có khối 2 | Hiểu vì sao các con dấu khử nhau |
| Công thức nghịch đảo Möbius | Dấu chân mèo ở trang 6 | Lấy lại quyển sổ từ các tổng |
| Trả lại | Chuỗi toàn hạt xanh | Khỏi bớt hai lần |
| $\varphi(n)=n\prod(1-\frac1p)$ | Mười hai ngọn đèn | Đếm số lạ mà không cần liệt kê |
| Chuỗi và vòng nguyên thủy | Chiếc vòng cắt ở sáu chỗ | Chia cho $n$ không còn dư |
| $p$ là ước của $a^p-a$ | Chỉ bỏ các chuỗi một màu | Thử số nguyên tố |

## Thử nghĩ xem

1. Hãy cộng các con dấu của mọi ước của 60. Rồi dùng các con dấu để tìm $\varphi(60)$.
2. Với ba màu, có bao nhiêu chuỗi thật bốn hạt, và bao nhiêu vòng thật?
3. Trong va li của $n$ có ba số nguyên tố khác nhau, có số xuất hiện vài lần. Bao nhiêu ước của $n$ có con dấu khác $0$?

::: {.answers}
**Lời giải.** 1. Tổng bằng $0$, như với mọi số lớn hơn 1. $\varphi(60)=60-30-20-12+10+6+4-2=16$. 2. $3^4-3^2=81-9=72$ chuỗi, vì con dấu của 4 là $0$. Vậy có $72:4=18$ vòng. 3. Chỉ những túi không có khối giống nhau mới được tính, nên mỗi số nguyên tố hoặc có mặt hoặc không: $2\cdot2\cdot2=8$. Bốn ước mang dấu cộng, bốn ước mang dấu trừ.
:::

## Ghi chú lịch sử

**Bài giảng không mất tiền.** August Ferdinand Möbius là con một của một thầy dạy khiêu vũ. Năm 1816 ông làm giáo sư thiên văn ở Leipzig. Ông giảng bài không hay lắm, nên sinh viên chịu trả tiền chẳng mấy ai đến. Ông đành phải rao rằng các buổi giảng của mình miễn phí thì người ta mới cho là đáng nghe. Năm 1832, bài báo của ông về cách biến một chuỗi số trở lại chuỗi ban đầu được in ra, trong đó có hàm mà ngày nay mang tên ông. Ông không đặt ký hiệu nào cho hàm ấy. Mãi đến năm 1874, Franz Mertens mới dùng chữ $\mu$. Vậy là các con dấu cộng trừ phải đợi 42 năm mới có tên treo trên quầy.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "August Ferdinand Möbius"; Jeff Miller, "Earliest Uses of Symbols of Number Theory".*

**Rất có thể, nhưng sai.** Năm 1897, cũng chính Mertens cộng các con dấu từ 1 đến $x$. Trong những gì ông tính, tổng ấy luôn nhỏ hơn $\sqrt x$, và ông cho rằng rất có thể lúc nào cũng vậy. Nếu đúng thì may mắn vô cùng, vì từ đó sẽ suy ra một giả thuyết quan trọng về các số nguyên tố, giả thuyết Riemann. Năm 1985, A. M. Odlyzko và H. J. J. te Riele chứng minh rằng ông đã nhầm. Chứng minh của họ không chỉ ra một số $x$ nào mà ở đó điều này hỏng. Vậy ta biết rằng ở đâu đó, tổng các con dấu sẽ vượt rào, nhưng không biết là ở đâu.

*Nguồn: MathWorld, E. W. Weisstein, "Mertens Conjecture"; MacTutor History of Mathematics, "Franz Mertens".*
