---
title: Chữ nhảy cóc một bước
form: 2
quote: "Dễ đến nỗi tôi quên mất vì sao."
by: "Khuyết danh, viết bằng phấn"
---

Trong nhà gác có một cái cân dùng để cân thư. Chiều hôm ấy, người gác cổng đem ra cân một chữ. Ông viết chữ *dễ* lên một mẩu giấy, đặt vào đĩa bên trái, rồi đặt vào đĩa bên phải một mẩu giấy trắng cùng cỡ. Ông đợi một lúc lâu, vì ông là người công bằng. Đòn cân vẫn nằm ngang. Ông nhấc mẩu giấy ra và ghi vào sổ rằng chữ ấy không nặng chút nào.

![Hình 1. Bên trái là chữ "dễ", bên phải là mẩu giấy trắng. Đòn cân không nhúc nhích.](figs/01-vi.svg)

Đó là chữ ở dòng 6 trên cánh cổng. Buổi sáng, Alice và Oliver đã thấy cả chứng minh treo trên dòng ấy. Dòng ấy nói rằng nếu $a^2$ là số chẵn thì $a$ là số chẵn, và điều này dễ. Bước ấy cần một lý do, mà người viết lại tặng cho một lời khen.

Chữ "dễ" có thể giúp được ai? Nếu bước ấy dễ thật thì người đọc tự thấy, chẳng cần ai bảo. Nếu không dễ thì chữ ấy cũng chẳng giúp gì, mà người đọc lại tưởng ai cũng hiểu, chỉ trừ mình. Người gác cổng thả mẩu giấy vào lò sưởi, rồi ba người bắt đầu đi tìm lý do.

## Đi ngược, trên giấy nháp

Tìm ra lý do theo thứ tự nào thì không cần chép lại theo thứ tự ấy. Lúc tìm, bám được vào đâu thì bắt đầu từ đó. Việc này làm trên giấy nháp, thứ giấy không ai xem, nên cứ thoải mái gạch xóa, bày sỏi ra bàn và đi giật lùi.

Oliver bắt đầu từ đầu, tức là từ $a^2$ chẵn, và không đi được bước nào. Cậu biết bình phương ấy chẵn nhưng không có lối nào chui vào bên trong. Alice liền bắt đầu từ cuối. Điều cô bé muốn có là $a$ chẵn. Thế nếu $a$ lẻ thì sao? Cô lấy số $5$, vì đó là số lẻ, lại đủ nhỏ để bày lên bàn.

Trước hết phải nói rõ hai chữ ấy nghĩa là gì. Số viên sỏi là **chẵn** nếu xếp được hết thành từng đôi. Số viên sỏi là **lẻ** nếu xếp xong còn thừa một viên. Vậy số chẵn là $2k$, số lẻ là $2k+1$, trong đó $k$ là số đôi. Với số $5$ ta có $2$ đôi và một viên thừa.

Rồi Alice bày bình phương của $5$: năm hàng, mỗi hàng năm viên. Cô đẩy hàng cuối và cột cuối tách ra một chút.

![Hình 2. Năm nhân năm viên sỏi. Ba trong bốn phần xếp được hết thành đôi, còn thừa một viên.](figs/02-vi.svg)

Bây giờ có bốn phần: $16+4+4+1=25$. Phần lớn gồm những hàng $4$ viên, hàng nào cũng chia hết thành đôi. Hai dải hẹp mỗi dải $4$ viên, cũng chia hết thành đôi. Viên sỏi ở góc thì không có bạn. Vậy $25$ là số lẻ, và nhìn hình là thấy vì sao. Viên thừa trong số $5$ gặp lại chính mình ở góc hình vuông.

Trong cách làm này không có chỗ nào cần đến riêng số $5$. Số lẻ nào cũng gồm $k$ đôi và một viên thừa, dù $k$ là bao nhiêu, và bình phương của số ấy cũng tách ra đúng bốn phần như vậy:

$$\begin{gathered}(2k+1)^2=4k^2+2k+2k+1\\=2(2k^2+2k)+1.\end{gathered}$$

Kết quả là hai lần một số tự nhiên, cộng thêm một. Với $k=2$ ta được $2\cdot12+1=25$. Vậy số lẻ nào cũng có bình phương lẻ, nói một lần cho tất cả các số lẻ.

Điều này cho biết gì về $a$? Bình phương của $a$ là số chẵn. Nếu $a$ lẻ thì bình phương của $a$ lẻ, mà không số nào vừa chẵn vừa lẻ. Vậy $a$ không lẻ, và đã không lẻ thì là chẵn. Đó chính là lý do còn thiếu. Lý do ấy đi vòng ra sau lưng rồi mới bước vào: thay vì "nếu bình phương chẵn thì số ấy chẵn", ta chứng minh "nếu số ấy không chẵn thì bình phương cũng không chẵn". Chương 3 gọi câu thứ hai là **mệnh đề phản đảo**, và hai câu ấy cùng nói một điều.

Nhờ vậy ta cũng biết số $4$ trong truyện 12.1 thiếu cái gì. Một số không chia hết cho $4$ có thể thừa ra $2$, chẳng hạn số $6$. Bình phương của $6$ là $36=4\cdot9$, và ở góc chẳng còn thừa viên nào.

## Đi xuôi, cho một người không có mặt ở đây

Bây giờ Oliver thuộc lý do ấy đến mức chỉ cần một dòng để viết: *a = 2k + 1, bình phương = 4k² + 4k + 1, lẻ.* Cậu rất tự hào về dòng này. Người gác cổng đeo kính vào.

Xin nói trước rằng người gác cổng chỉ đọc những gì có trên giấy. Ông không đọc điều ta định viết, và ông không đoán hộ. Khi có một chữ cái được giới thiệu đàng hoàng, ông đứng dậy cúi chào như đón khách. Khi một chữ cái tự bước vào mà không ai nói gì, ông ngồi yên nhìn cho tới lúc có người đỏ mặt.

| Oliver viết | Người gác cổng hỏi | Oliver viết lại |
|---|---|---|
| a = 2k + 1 | $a$ là ai, còn $k$ là ai? | Gọi $a$ là một số lẻ. Khi đó có một số tự nhiên $k$ sao cho $a=2k+1$ |
| bình phương = 4k² + 4k + 1 | Bình phương của ai? | Vậy $a^2=4k^2+4k+1$ |
| lẻ | Cái gì lẻ, và vì sao? | Số này là $2(2k^2+2k)+1$, hai lần một số tự nhiên cộng thêm một. Vậy $a^2$ là số lẻ |

Một dòng thành ra ba câu, và người gác cổng cúi chào hai lần. Lần thứ hai cũng cần như lần thứ nhất. Chưa biết $k$ là gì thì không ai nói được $2k+1$ là gì. Nếu $k$ bằng $\frac12$ thì $2k+1$ bằng $2$, mà $2$ thì không lẻ chút nào.

::: {.verse}
**Chữ cái là khách**

| Viết cho người ở nơi xa,
|     Trong đầu ta nghĩ, người ta chẳng tường.
| Chữ nào mới bước ra đường,
|     Xin thưa tên họ, rồi nhường bước sau.
|
| Đừng cho hai số chung nhau
|     Một tên gọi, kẻo về sau lẫn hoài.
| Bước nào khó, viết cho dài,
|     Bước nào dễ thật, chẳng ai cần lời.
:::

Lời khuyên về hai số chung một tên có nguyên do hẳn hoi. Ở cuối trang của Oliver có chỗ cả $a$ lẫn $b$ đều chẵn. Cậu biết chẵn nghĩa là gì, nên cậu viết $a=2k$, rồi viết tiếp $b=2k$. Người gác cổng cúi chào chữ $k$ thứ nhất. Đến chữ $k$ thứ hai, ông nhổm lên, dừng lại, rồi hỏi hình như ta đã gặp nhau rồi thì phải.

![Hình 3. Một chữ cái cho hai số. Nếu a và b đều là 2k thì hai số ấy bằng nhau.](figs/03-vi.svg)

Nếu $k$ là một số thì $a$ và $b$ đều là $2k$, và $\frac ab$ bằng $1$. Lúc đầu Oliver có một phân số mà bình phương bằng $2$, bây giờ bình phương của phân số ấy lại bằng $1$. Trong đầu cậu thì chẳng bước nào sai, vì ở đó có hai số khác nhau mang chung một biệt danh. Nhưng trên giấy chỉ có một số. Từ đầu đến cuối một chứng minh, một chữ cái chỉ thay cho một thứ. Thứ khác thì cần chữ cái khác.

## Những chữ nhỏ cũng có việc

Ba người xem đến cả những chữ nhỏ. Viết thư cho cô cho dì, ta chọn chữ sao cho êm tai. Trong một chứng minh, mỗi chữ nhỏ có một việc, và người đọc trông vào đó mà đi.

| Chữ | Việc của chữ ấy | Người đọc có thể hỏi |
|---|---|---|
| gọi, cho | Đưa một chữ cái vào. Chữ cái ấy là một thứ bất kỳ trong loại của mình | Thuộc loại nào? |
| giả sử | Mở ra một thế giới đi mượn | Thế giới ấy khép lại ở đâu? |
| vậy, suy ra | Báo rằng câu này rút ra từ những điều ở trên | Từ dòng nào? |
| vì, theo | Gọi tên lý do | Điều ấy đã chứng minh ở đâu? |
| có, tồn tại | Nói rằng có một thứ như thế, và đặt tên cho thứ ấy | Ai bảo là có? |
| chỉ cần chứng minh | Đổi đích đến | Vì sao tới đích mới thì cũng tới đích cũ? |
| trái với | Khép lại thế giới đi mượn | Trái với dòng nào? |

Trong bảng không có chữ *dễ*. Chữ ấy không có việc gì làm.

![Hình 4. Giấy nháp và bản sạch. Lúc tìm thì bắt đầu từ đích. Lúc viết thì bắt đầu từ điều đã cho.](figs/04-vi.svg)

## Viết bao nhiêu thì đủ?

Alice đã thấy một bước bị bỏ sót gây ra chuyện gì, nên cô quyết không bỏ sót điều gì nữa. Trang của cô dài $41$ dòng. Dòng 17 nói rằng $2\cdot2=4$ và giải thích vì sao. Dòng 23 nói rằng dòng 22 chính là dòng 21 đã bỏ ngoặc. Dòng nào cũng đúng. Người gác cổng kiểm tra từng dòng một, và tới cuối trang thì ông không nói được là vừa chứng minh xong điều gì. Đường đi vẫn nằm đâu đó trong trang giấy, như chiếc chìa khóa trong đống rơm.

Vậy có thể hỏng ở cả hai phía. Viết ít quá thì người đọc phải làm thay việc của người viết. Viết nhiều quá thì người đọc chỉ thấy sỏi mà không thấy đường. Thước đo ở đây là người đọc: một người biết những điều ta đã biết, chịu khó, nhưng không nhìn được vào đầu ta. **Mỗi bước nên vừa đủ để người đọc ấy kiểm tra trong vài giây.** Khi đó $2\cdot2=4$ chẳng cần một dòng nào, còn "$a^2$ chẵn nên $a$ chẵn" thì một dòng không đủ.

Bước nào cần một chứng minh nho nhỏ của riêng mình thì được một chỗ riêng. Ta viết bước ấy ra trước, có khẳng định hẳn hoi, về sau chỉ cần gọi tên. Khẳng định nhỏ như thế gọi là **bổ đề**. Bổ đề ở đây được dùng hai lần, một lần cho $a$, một lần cho $b$, nên trong bổ đề ta viết một chữ thứ ba là $n$, thay được cho cả hai.

![Hình 5. Ba trang của cùng một chứng minh: ít quá, nhiều quá, và lý do có chỗ riêng.](figs/05-vi.svg)

Đây là bản sạch, đúng như khi nằm trên bàn người gác cổng lúc năm giờ chiều.

> **Bổ đề.** Cho $n$ là một số tự nhiên. Nếu $n^2$ chẵn thì $n$ chẵn.
>
> *Chứng minh.* Ta chỉ ra rằng số lẻ có bình phương lẻ. Gọi $n$ là một số lẻ. Khi đó có một số tự nhiên $k$ sao cho $n=2k+1$. Vậy $n^2=4k^2+4k+1=2(2k^2+2k)+1$, và đây là số lẻ. Do đó, nếu $n^2$ chẵn thì $n$ không lẻ, tức là $n$ chẵn.
>
> **Khẳng định.** Không phân số nào có bình phương bằng $2$.
>
> *Chứng minh.* Ta dùng phản chứng. Giả sử có một phân số mà bình phương bằng $2$. Viết phân số ấy ở dạng tối giản là $\frac ab$, với $a$ và $b$ là số tự nhiên, $b$ khác $0$. Khi đó $a^2=2b^2$. Vậy $a^2$ chẵn, và theo bổ đề thì $a$ chẵn. Vậy có một số tự nhiên $c$ sao cho $a=2c$. Thay vào, ta được $4c^2=2b^2$, suy ra $b^2=2c^2$. Vậy $b^2$ chẵn, và theo bổ đề thì $b$ chẵn. Như thế $2$ là ước chung của $a$ và $b$. Điều này trái với việc $\frac ab$ tối giản. Vậy không phân số nào có bình phương bằng $2$.

## Con đường đã đi

![Hình 6. Điều gì nằm trên điều gì. Bổ đề đứng vào chỗ của ô trống, và đỡ hai bước.](figs/06-vi.svg)

Người gác cổng cầm bút chì đi hết trang giấy, và lần này bàn tay không dừng lại. Ông cúi chào hai lần trong bổ đề và ba lần trong phần khẳng định. Rồi ông gấp trang giấy, trả cho hai bạn. Ông không đem dán lên cổng.

Oliver hỏi trang ấy sai ở đâu. Ông bảo có lẽ chẳng sai ở đâu cả. Nhưng từ nãy tới giờ, người đọc lại cũng chính là hai người viết, mà người viết đọc trang của mình thì chỉ thấy điều mình định nói. Sau nhà gác có một con mương, bắc qua mương là một chiếc cầu nhỏ chưa từng quen biết hai bạn. Liệu ta có thấy được lỗi trên trang giấy của chính mình không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Hai trang giấy.** Trên giấy nháp, ta làm theo thứ tự nào cũng được, thường là đi ngược từ đích. Sau đó ta viết chứng minh theo chiều xuôi, cho một người đọc đã biết các kết quả trước đó và không có cách nào hỏi lại ta.
>
> **Quy tắc cho bản sạch.**
>
> 1. Nói mỗi chữ cái là loại gì trước khi dùng. Một chữ cái chỉ thay cho một thứ.
> 2. Giả sử điều gì thì nói ra, và nói cả chỗ điều giả sử ấy kết thúc.
> 3. Cho mỗi bước một lý do mà người đọc kiểm tra được trong vài giây.
> 4. Bước nào cần chứng minh riêng thì viết thành bổ đề, đặt trước chỗ dùng tới.
> 5. Kết thúc bằng điều cần chứng minh, nói đúng như trong khẳng định.
>
> **Bổ đề.** Với mọi $n\in\mathbb N$: nếu $n^2$ chẵn thì $n$ chẵn. Phần chứng minh làm việc với mệnh đề phản đảo: nếu $n=2k+1$ thì $n^2=2(2k^2+2k)+1$.

Cách đọc các ký hiệu: $\mathbb N$ là tập hợp các số tự nhiên $0,1,2,3$ và tiếp theo nữa, còn $n\in\mathbb N$ nói rằng $n$ là một trong các số ấy. Một chữ nhỏ như $k$ chỉ có nghĩa từ chỗ được giới thiệu cho tới hết chứng minh ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giấy nháp và bản sạch | Một mũi tên đi lên, một mũi tên đi xuống | Tìm trước, viết sau |
| Giới thiệu từng chữ cái | Người gác cổng đứng dậy cúi chào | Người đọc biết đang nói về cái gì |
| Một chữ cái, một thứ | Hai vị khách chung một tên | Hai số không vô tình thành bằng nhau |
| Viết vừa đủ | Trang giấy 41 dòng không thấy đường | Người đọc kiểm tra được từng bước mà vẫn thấy cả con đường |
| Bổ đề | Tấm ván có chỗ riêng | Nêu lý do một lần, dùng nhiều lần |
| Lẻ nhân lẻ là lẻ | Viên sỏi ở góc | Lý do còn thiếu của dòng 6 |

## Thử nghĩ xem

1. Hãy viết chuỗi sau thành những câu trọn vẹn và giới thiệu từng chữ cái: "n chẵn → n = 2k → n² = 4k² → chẵn".
2. Oliver chứng minh rằng tổng của hai số lẻ là số chẵn: "Hai số ấy là $2k+1$ và $2k+1$. Tổng là $4k+2=2(2k+1)$, nên chẵn." Hãy thử với $3$ và $5$. Cậu đã chứng minh được điều gì, và phải sửa thế nào?
3. Trong bản sạch, câu nào mở ra thế giới đi mượn, câu nào khép lại?

::: {.answers}
**Lời giải.** 1. Chẳng hạn: "Gọi $n$ là một số chẵn. Khi đó có một số tự nhiên $k$ sao cho $n=2k$. Vậy $n^2=4k^2=2\cdot2k^2$. Số này là hai lần một số tự nhiên, nên $n^2$ chẵn." 2. Tổng $3+5$ là $8$, mà $8$ không có dạng $4k+2$. Dùng một chữ cho cả hai số thì cậu mới chỉ chứng minh rằng một số lẻ cộng với chính nó là số chẵn. Hãy lấy hai chữ: $2k+1$ và $2m+1$, với $k$ và $m$ là số tự nhiên. Tổng là $2k+2m+2=2(k+m+1)$, nên chẵn. 3. Câu "Giả sử có một phân số mà bình phương bằng $2$" mở ra. Câu "Điều này trái với việc $\frac ab$ tối giản" khép lại.
:::

## Ghi chú lịch sử

**Một chữ, nhiều giờ làm việc.** Nathaniel Bowditch, một người Mỹ từng đi biển, đã dịch bốn tập đầu trong bộ sách lớn của Laplace về chuyển động trên bầu trời. Laplace hay bỏ bớt các bước. Bowditch kể rằng cứ gặp câu "Vậy hiển nhiên là" của Laplace thì ông biết chắc mình sắp phải làm việc cực nhọc nhiều giờ để lấp cái hố ấy và tìm xem điều đó hiển nhiên ra sao. Một trong những mục đích của ông là bổ sung các bước còn thiếu trong nguyên bản. Phần chú giải của ông làm bộ sách dài gấp đôi. Bốn tập ra đời từ năm 1829 đến năm 1839, và ông tự trả tiền in, hết 12 000 đô la.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "Nathaniel Bowditch", tiểu sử và trang trích dẫn.*
