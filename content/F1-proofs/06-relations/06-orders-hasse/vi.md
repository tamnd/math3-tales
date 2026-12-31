---
title: Đám rước không ai chịu đi đầu
form: 2
quote: "Tôi thổi bốn nhịp đầu đến ba chục lần. Lần nào họ cũng chỉ cúi chào nhau."
by: "Người thợ bánh, hôm ấy cầm kèn"
---

Mười giờ là đám rước phải lên đường, vậy mà mười rưỡi rồi mọi người vẫn còn đứng nói "xin mời ông đi trước".

Hôm ấy là thứ Bảy, mới chỉ tập thử ngoài quảng trường. Tám người sẽ đi rước, những người còn lại đứng xem và góp ý. Ông thị trưởng đã lo trước mọi chuyện. Để không ai cãi nhau vì chỗ đứng, ông lấy các huy hiệu ra làm quy tắc. Thị trấn này có ba loại huy hiệu. Ai giúp việc ở tòa thị chính thì được *chìa khóa*, ai làm việc ban đêm thì được *ngọn đèn*, ai quét quảng trường thì được *cái chổi*. Quy tắc viết thế này: *Nếu người kia có đủ mọi huy hiệu của bạn thì bạn đi trước người ấy.* Như vậy người nhiều huy hiệu nhất sẽ đi sau cùng, đúng kiểu một đám rước tử tế.

Đứng đầu hàng là bác sĩ. Ông ngoái lại nhìn, thấy có gì chưa ổn, bèn cúi chào. Bên lề, người thợ bánh lại thổi bốn nhịp đầu.

![Hình 1. Buổi tập sáng thứ Bảy. Ai cũng có lý do để chờ, trừ một người chẳng biết mình có trong đám rước.](figs/01-vi.svg)

## Ai đeo huy hiệu gì

Oliver đi hỏi từng người rồi ghi lại. Người thợ bánh kia chẳng đeo gì. Mãi đến hôm thứ Tư thị trấn mới nhớ ra ông, và cho đến giờ chưa ai nghĩ tới chuyện tặng ông một cái huy hiệu.

| Người | Huy hiệu | Phải chờ ai |
| --- | --- | --- |
| người thợ bánh kia | không có gì | không phải chờ ai |
| bác sĩ | chìa khóa | người thợ bánh kia |
| thợ rèn | ngọn đèn | người thợ bánh kia |
| người quét ống khói | cái chổi | người thợ bánh kia |
| cô giáo | chìa khóa, ngọn đèn | người thợ bánh kia, bác sĩ, thợ rèn |
| người làm vườn | chìa khóa, cái chổi | người thợ bánh kia, bác sĩ, người quét ống khói |
| bác gác đêm | ngọn đèn, cái chổi | người thợ bánh kia, thợ rèn, người quét ống khói |
| thị trưởng | cả ba thứ | tất cả những người kia |

Nhìn bảng là thấy ngay. Bác sĩ phải chờ người thợ bánh kia. Còn ông này thì đang đứng cạnh đài phun nước, tay xách giỏ bánh, định bụng xem đám rước. Ông tưởng không có huy hiệu thì mình chẳng có phần trong đám rước. Nhưng quy tắc nói khác. Mọi huy hiệu của ông thì ai cũng có đủ, vì có cái nào đâu mà thiếu. **Vậy ông đi trước tất cả những người kia, và cả quảng trường chỉ có mình ông là đi đầu được.**

## Một thứ tự có chỗ trống

Ta viết $a\preceq b$ nếu $b$ đeo đủ mọi huy hiệu mà $a$ đeo. Đọc $a\preceq b$ là "$a$ đi trước $b$". Trong bốn câu hỏi trên các cánh cửa tòa thị chính, quan hệ này qua được ba. Ai cũng đeo đủ huy hiệu của chính mình, nên $a\preceq a$: nó phản xạ. Nếu $b$ có đủ huy hiệu của $a$, và $c$ có đủ huy hiệu của $b$, thì $c$ có đủ huy hiệu của $a$: nó bắc cầu. Và nếu hai bộ huy hiệu mà bộ này chứa bộ kia, bộ kia cũng chứa bộ này, thì đó là cùng một bộ: nó phản đối xứng. Quan hệ có ba tính chất ấy gọi là **thứ tự bộ phận**.

Hãy so với quy tắc chia phường. Ở đó tính chất thứ hai là *đối xứng*, và người ta đứng cạnh nhau. Ở đây là *phản đối xứng*, và người ta đứng trước sau. Chỉ khác một tính chất, mà một phường đã thành một đám rước.

Nhưng sao lại chỉ là *bộ phận*? Hãy lấy bác sĩ có chìa khóa và bác thợ rèn có ngọn đèn. Ông thị trưởng muốn gỡ rối giúp họ. "Bác sĩ không đi trước thợ rèn," ông nói, "vậy thì thợ rèn đi trước bác sĩ." Sai ở đâu? Sai ở hai chữ *vậy thì*. Bác thợ rèn cũng đâu có chìa khóa, nên chẳng ai trong hai người có đủ huy hiệu của người kia. Về hai người này quy tắc không nói gì, chiều nào cũng không. Họ *không so sánh được* với nhau. Hai người cùng có đúng một huy hiệu thì cũng chẳng ích gì. Thế là số huy hiệu bằng nhau, mà quy tắc có hỏi đến số huy hiệu bao giờ đâu.

![Hình 2. Cô giáo có đủ huy hiệu của bác sĩ, nên bác sĩ đi trước cô. Bác sĩ và thợ rèn thì không so sánh được: mỗi người có một thứ mà người kia thiếu.](figs/02-vi.svg)

Thứ tự mà trong đó hai phần tử nào cũng so sánh được với nhau gọi là **thứ tự toàn phần**. Các số xếp theo độ lớn là như thế, các từ trong từ điển cũng vậy. Nhiều thứ tự khác thì không:

| Thứ tự | $a$ đi trước $b$ nếu | Hai phần tử không so sánh được |
| --- | --- | --- |
| Các số theo độ lớn | $a\leq b$ | không có: thứ tự toàn phần |
| Các từ trong từ điển | $a$ đứng ở trước, hoặc $a=b$ | không có: thứ tự toàn phần |
| Gia phả | $a$ là tổ tiên của $b$, hoặc $a=b$ | hai anh em họ |
| Các bộ huy hiệu | $a$ là tập con của $b$ | $\{\text{chìa khóa}\}$ và $\{\text{ngọn đèn}\}$ |
| Các số từ $1$ trở lên, theo "chia hết" | $b$ chia hết cho $a$ | $4$ và $6$ |

::: {.verse}
**Xin mời đi trước**

| Một ông khóa bạc cầm tay,
| Một ông đèn sáng đứng ngay bên đường.
| Cúi chào, mời mọc, nhún nhường,
| Giở tờ quy tắc, tỏ tường gì đâu!
| Chẳng ai đi trước, đi sau,
| Kèn còn thổi mãi một câu đón chào.
:::

## Hai ngọn đèn

Đúng lúc ấy ông chủ cối xay chạy tới. Ông vừa tìm được trong ngăn kéo một cái huy hiệu ngọn đèn, thế là ông cũng có phần. Bây giờ bác thợ rèn có đúng một ngọn đèn, và ông chủ cối xay cũng có đúng một ngọn đèn. Theo quy tắc, thợ rèn đi trước chủ cối xay, mà chủ cối xay cũng đi trước thợ rèn. Hai người cúi chào nhau, và cứ thế thì chắc đến giờ vẫn còn chào. Hai người khác nhau mà cả hai chiều đều đúng: đó chính là điều mà tính phản đối xứng không cho phép.

Vậy quy tắc này không phải là một thứ tự bộ phận trên *chín người ấy*. Nó là thứ tự trên *các bộ huy hiệu*. Giáo sư Abel bảo rằng hai người kia đi với nhau như trong một phường: "có cùng bộ huy hiệu" là một quan hệ tương đương, và quy tắc chỉ hỏi về huy hiệu, nên nó xác định tốt cho các lớp. Thợ rèn và chủ cối xay là một lớp, chung một chỗ trong thứ tự. Còn ở chỗ ấy ai bước trước thì hai người tung đồng xu. Bác thợ rèn thắng.

## Dây thừng

Với những chuyện rắc rối còn lại, ông thị trưởng có sẵn một cách. Hãy căng một sợi dây từ mỗi người đến tất cả những ai đi sau người ấy, thế là hết nhầm. Chữ *sau* thì ông hiểu đúng như quy tắc, nên mỗi người còn được một sợi dây nối với chính mình. Có $27$ cặp, ông lấy $27$ sợi dây. Sau đó thì chẳng ai nhúc nhích được nữa.

![Hình 3. Tất cả các cặp của quy tắc vẽ thành mũi tên, có 27 cái. Tám cái là vòng, vì theo quy tắc ai cũng đi trước chính mình.](figs/03-vi.svg)

"Sợi nào cho mình biết thêm điều gì mới?" Alice hỏi. Cô gỡ tám cái vòng trước, vì thứ tự bộ phận nào mà chẳng có chúng. Rồi đến sợi dây từ người thợ bánh kia đến ông thị trưởng. Điều ấy đã biết nhờ những sợi khác: từ người thợ bánh kia đến bác sĩ, rồi đến cô giáo, rồi đến ông thị trưởng. Nếu ở giữa có người thì sợi dây chỉ là một lối tắt, và lúc nào cần, tính bắc cầu sẽ cho lại nó. Cô tìm được bảy lối tắt như thế. Còn lại $27-8-7=12$ sợi dây.

Mười hai sợi này thì không gỡ được sợi nào. Giữa người thợ bánh kia và bác sĩ không có ai, nên gỡ sợi ấy ra là không còn biết ai trước ai sau. Ta nói $b$ **phủ** $a$ nếu $b$ đi sau $a$ và không có phần tử thứ ba nào nằm giữa. Hình chỉ vẽ những sợi dây ấy, người đi sau luôn vẽ cao hơn, gọi là **biểu đồ Hasse**. Hình này không cần mũi tên, vì cứ đi lên là đúng chiều.

![Hình 4. Vẫn quy tắc ấy với 12 đoạn nối. Người này đi trước người kia khi và chỉ khi có một đường chỉ đi lên từ người này đến người kia. Từ người thợ bánh kia lên ông thị trưởng có sáu đường, một đường được tô màu.](figs/04-vi.svg)

Nhìn hình này có đọc lại được hết không? Có. Nếu có một đường đi lên thì tính bắc cầu nối các đoạn của nó lại. Còn nếu $a$ đi trước $b$ mà không có đoạn nối thì ở giữa phải có người. Đặt người ấy vào, rồi lại hỏi như thế với hai khoảng mới. Chỉ có tám bộ huy hiệu nên việc này phải dừng, và lúc ấy ta có một đường gồm toàn đoạn nối.

## Cây cầu hẹp

Đường rước đi qua chiếc cầu bộ hành ở nhà ga, mà trên cầu mỗi lần chỉ một người đi lọt. Vậy cái thứ tự có chỗ trống kia phải biến thành một hàng một. Có làm được không, mà vẫn đúng quy tắc?

Cứ mỗi lượt, ta cho đi một người không phải chờ ai còn ở quảng trường. Lúc nào cũng có người như thế. Cứ hỏi một người bất kỳ. Nếu người ấy đang chờ ai thì quay sang hỏi người được chờ, và cứ thế. Người được hỏi sau lần nào cũng ít huy hiệu hơn người trước, nên chẳng mấy chốc là phải dừng. Đi đầu là người thợ bánh kia. Tiếp theo có ba người đi được: bác sĩ, thợ rèn và người quét ống khói, muốn chọn ai cũng được. **Chỗ nào quy tắc im lặng thì ta được tự quyết, và quyết cách nào cũng ra một thứ tự toàn phần hợp với quy tắc.**

![Hình 5. Một cách xếp hàng để qua cầu. Mỗi sợi dây trong 12 sợi vẽ thành một vòng cung, và vòng nào cũng đi sang phải. Ông chủ cối xay đi ngay sau thợ rèn.](figs/05-vi.svg)

Có bao nhiêu cách xếp hàng như thế? Người thợ bánh kia đứng đầu, ông thị trưởng đứng cuối. Trong sáu người ở giữa, ba người có một huy hiệu xếp được $3\cdot2\cdot1=6$ kiểu. Giả sử đó là bác sĩ, thợ rèn, rồi người quét ống khói. Cô giáo chỉ phải chờ hai người đầu. Nếu cô đi trước người quét ống khói thì ngay sau cô là ông, và hai người cuối xếp được $2$ kiểu. Nếu cô đi sau ông thì cả ba người có hai huy hiệu đứng ở cuối, xếp được $6$ kiểu. Thế là $2+6=8$, và tất cả có $6\cdot8=48$ cách xếp hàng. Vậy mà ông thị trưởng cứ đi tìm cách đúng duy nhất.

## Con đường đã đi

Người thợ đồng hồ vẽ hình cuối cùng. Với các bánh xe của ông, chỉ những số là ước của $12$ mới đáng kể, và quan hệ "chia hết" cũng xếp thứ tự cho chúng. Ở đây $6$ lớn hơn $4$ mà không đi sau $4$, vì $6$ không chia hết cho $4$.

![Hình 6. Sáu ước của 12, xếp thứ tự theo quan hệ "chia hết". Từ 3 có một đường đi lên đến 12. Giữa 4 và 6 thì không có đường nào chỉ đi lên.](figs/06-vi.svg)

![Hình 7. Cái gì dựa vào cái gì. Ba tính chất làm nên thứ tự bộ phận. Nhờ bắc cầu và hữu hạn nên 12 đoạn nối là đủ. Và vì không bao giờ đi vòng tròn nên lúc nào cũng xếp được thành một hàng.](figs/07-vi.svg)

::: {.verse}
**Cứ đi lên**

| Dây mình nối với chính mình,
| Gỡ ra thì cũng rành rành là ta.
| Lối nào đi tắt thật xa,
| Bỏ luôn, vì đã có ba chặng gần.
| Còn mười hai sợi thật cần,
| Cứ lên từng nấc, lần lần tới nơi.
:::

Mười một rưỡi, người thợ bánh kia đặt giỏ xuống, vuốt lại tạp dề rồi bước đi. Tiếng kèn cất lên, và cả đám rước nối theo sau ông, cứ như chưa từng có gì khó khăn. Đi đầu là một người còn chưa chắc người ta có gọi mình không. Đi cuối là ông thị trưởng với cả ba huy hiệu, và ông đã ngước nhìn lên vách đá, nơi Chủ nhật này phải treo một vòng hoa. Ai là người sau cùng, và cái gì ở trên tất cả mọi người?

## Bí mật toán học

> **Thứ tự bộ phận.** Quan hệ $\preceq$ trên tập hợp $A$ là một thứ tự bộ phận nếu nó phản xạ, phản đối xứng và bắc cầu.
>
> **So sánh được, toàn phần.** Hai phần tử $a$ và $b$ so sánh được với nhau nếu $a\preceq b$ hoặc $b\preceq a$. Nếu hai phần tử bất kỳ của $A$ đều so sánh được thì $\preceq$ là một thứ tự toàn phần.
>
> **Biểu đồ Hasse.** Cho $A$ hữu hạn, và cho $a\prec b$ nghĩa là $a\preceq b$ và $a\neq b$. Khi đó $b$ phủ $a$ nếu $a\prec b$ và không có $c$ nào với $a\prec c\prec b$. Ta vẽ $b$ cao hơn $a$ mỗi khi $a\prec b$, và chỉ vẽ đoạn nối nếu $b$ phủ $a$. Khi đó $a\preceq b$ khi và chỉ khi có một đường chỉ đi lên từ $a$ đến $b$. Đường ấy có thể có độ dài $0$.
>
> **Xếp thành một hàng.** Với mỗi thứ tự bộ phận trên một tập hữu hạn, có một thứ tự toàn phần $\leq$ trên tập ấy sao cho $a\leq b$ mỗi khi $a\preceq b$.

Đọc $a\preceq b$ là "$a$ đi trước $b$, hoặc chính là $b$", còn $a\prec b$ là "$a$ thật sự đi trước $b$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Thứ tự bộ phận | Ai có đủ huy hiệu của tôi thì đi sau tôi | Xếp trước sau, có thể có chỗ trống |
| Không so sánh được | Chìa khóa và ngọn đèn | Đừng kết luận *vậy thì ngược lại* |
| Hai người cùng huy hiệu | Thợ rèn và chủ cối xay cúi chào nhau | Thấy rõ thứ được xếp là huy hiệu, không phải người |
| Biểu đồ Hasse | 12 sợi dây thay cho 27 | Vẽ một thứ tự sao cho đọc được |
| Thứ tự toàn phần hợp quy tắc | Hàng một trên cây cầu hẹp | Làm lần lượt từng việc |

## Thử nghĩ xem

1. Vẽ biểu đồ Hasse của các ước của $18$, xếp thứ tự theo quan hệ "chia hết". Có bao nhiêu đoạn nối, và những cặp nào không so sánh được?
2. Trong tám bộ huy hiệu, những bộ nào so sánh được với $\{\text{chìa khóa}\}$, kể cả chính nó?
3. Trên các số nguyên, cho $a$ đi trước $b$ nếu $a=b$ hoặc $a<b-1$. Đây có phải thứ tự bộ phận không? Có phải thứ tự toàn phần không?

::: {.answers}
**Lời giải.** 1. Các ước là $1;\ 2;\ 3;\ 6;\ 9;\ 18$. Các đoạn nối đi từ $1$ lên $2$ và $3$, từ $2$ lên $6$, từ $3$ lên $6$ và $9$, từ $6$ và $9$ lên $18$: bảy đoạn. Không so sánh được là $2$ với $3$, $2$ với $9$, và $6$ với $9$. 2. Năm bộ: bộ rỗng, chính $\{\text{chìa khóa}\}$, chìa khóa và ngọn đèn, chìa khóa và cái chổi, và bộ đủ ba thứ. 3. Đây là một thứ tự bộ phận. Để thấy nó bắc cầu, cho $a<b-1$ và $b<c-1$. Khi đó $a<b-1<c-2$, nên $a<c-1$. Nếu $a=b$ hoặc $b=c$ thì không phải làm gì. Hai số khác nhau mà đúng cả hai chiều thì $a<b$ và $b<a$, không thể có. Nó không toàn phần: $0$ và $1$ không so sánh được, vì $0<0$ là sai.
:::

## Ghi chú lịch sử

**Bộ dây cương bọc xích.** Ngày 30 tháng 9 năm 1661, một sứ thần Thụy Điển vào thành London, và xe ngựa của sứ thần Tây Ban Nha với xe ngựa của sứ thần Pháp đánh nhau để giành chỗ ngay sau ông. Samuel Pepys ghi trong nhật ký rằng phía Tây Ban Nha đã lót xích sắt vào dây cương để không ai cắt được. Họ thắng, và mấy người cùng ba con ngựa kéo xe của phía Pháp bị giết. Ngày nay đã có quy tắc. Theo Điều 16 của Công ước Vienna năm 1961, những người đứng đầu cơ quan đại diện cùng một cấp được xếp thứ tự theo ngày giờ nhận chức.

*Nguồn: Nhật ký của Samuel Pepys, 30 tháng 9 năm 1661, pepysdiary.com. Công ước Vienna về quan hệ ngoại giao, 1961, Điều 16.*

**Đếm các thứ tự.** Có bao nhiêu cách đặt một thứ tự bộ phận trên $n$ vật khác nhau? Một vật thì có $1$ cách, hai vật có $3$, ba vật có $19$, bốn vật có $219$, và năm vật đã có $4231$. Những số tiếp theo tìm được nhờ máy tính đếm rất lâu. Tháng 6 năm 2026, Rafael Ayala đưa lên mạng một bài báo có con số cho $n=19$. Trong bộ Bách khoa toàn thư các dãy số nguyên, nơi các số này mang tên A001035, danh sách nay đã đến $n=21$.

*Nguồn: The On-Line Encyclopedia of Integer Sequences, A001035. Rafael Ayala, arXiv 2606.31526.*
