---
title: Đường về của chiếc áo
form: 2
quote: "Tôi xin lại chiếc mũ, và được phát cho một căn phòng tối."
by: "Một ông khách nhỏ người, bên quầy gửi áo"
---

Khi bài hát cuối cùng dứt, khách ùa xuống cầu thang cùng một lúc, ai cũng muốn lấy áo trước người khác. Ông Loxenn vẫn đón họ theo đúng một kiểu. Ông không đợi ai hỏi. Ông đi dọc thanh treo dài, gỡ lần lượt từng chiếc áo khỏi móc và gọi to số tấm vé của chủ áo.

Tối thứ Sáu, Oliver đi theo sau lắng nghe. "Mười chín!" ông gọi ở móc 37, và một bà cầm vé 19 bước tới. Trong tay ông chẳng có danh sách nào. Quy tắc lúc treo áo là vé $n$ về móc $2n-1$: nhân đôi, rồi bớt một. Quy tắc ấy dẫn từ vé tới móc. Ông Loxenn thì đi ngược lại, mà đi nhanh.

Có phải quy tắc nào cũng đi ngược được như thế không?

## Bước cuối gỡ trước

Oliver được phép thử. Cậu đứng trước móc 37 và nghĩ: lúc treo là "nhân đôi, rồi bớt một", vậy lúc lấy là "chia đôi, rồi thêm một". Nửa của 37 là 18,5, thêm một thành 19,5. Cậu dõng dạc gọi vé số mười chín rưỡi, và chẳng ai bước tới.

Hai bước của cậu đều đúng, chỉ thứ tự là sai. Khi treo áo, bớt một là bước làm **sau cùng**. Bước ấy nằm trên cùng, nên phải gỡ ra trước. Thêm một: 38. Rồi chia đôi: 19.

![Hình 1. Ở trên là đường đi, ở dưới là đường về. Bước cuối của đường đi là bước đầu của đường về.](figs/01-vi.svg)

| Móc | Chia đôi, rồi thêm một | Thêm một, rồi chia đôi | Vé |
|---:|---:|---:|---:|
| 5 | 3,5 | $\frac62=3$ | 3 |
| 37 | 19,5 | $\frac{38}2=19$ | 19 |
| 239 | 120,5 | $\frac{240}2=120$ | 120 |

Với giày và tất thì ai cũng biết điều này. Buổi sáng, tất xỏ trước giày. Buổi tối, giày cởi trước tất. Người nào từng thử giữ nguyên thứ tự buổi sáng thì hiểu ngay vì sao.

Viết bằng ký hiệu, ta tìm số $n$ sao cho $2n-1=h$ và giải ra: $2n=h+1$, nên $n=\frac{h+1}2$. Một quy tắc dẫn về như vậy được gọi là **hàm ngược**. Muốn chắc chắn, ta đi thử cả hai vòng. Từ vé tới móc rồi trở về: $\frac{(2n-1)+1}2=n$. Từ móc tới vé rồi trở về: $2\cdot\frac{h+1}2-1=h$. Vòng nào cũng về đúng chỗ xuất phát, với mỗi vé từ 1 đến 120 và mỗi móc lẻ từ 1 đến 239. Ở đây ta chỉ tính móc lẻ, vì móc chẵn để treo ô.

## Những chiếc mũ

Trong lúc áo lần lượt ra về, Oliver tìm một việc cho riêng mình, và cậu thấy mấy chiếc mũ. Có năm chiếc để trên quầy. Muốn giúp một tay, cậu xếp mũ theo màu. Cậu có bốn ngăn kệ: đen, nâu, xám và trắng. Mỗi chiếc mũ được đúng một ngăn, nên đây là một hàm, và trông rất đẹp mắt.

Rồi một ông khách nhỏ người đến xin lại mũ, chiếc mũ màu đen. Oliver ra ngăn đen, và đường về của cậu dừng ở đó, vì trong ngăn có ba chiếc. Cậu lấy chiếc đầu tiên. Chiếc mũ tụt qua tai, qua mắt, xuống tận cằm ông khách, và từ bên trong ông nhận xét rằng hôm nay trời tối sớm. Còn ông khách cao lớn đứng cạnh thì được trao chiếc nhỏ nhất trong ba chiếc.

![Hình 2. Năm chiếc mũ trên bốn ngăn kệ. Ngăn đen có ba chiếc, còn ngăn trắng không có chiếc nào.](figs/02-vi.svg)

::: {.verse}
**Ông nhỏ và chiếc mũ to**

| Có ông thấp bé đến xin:
| "Mũ đen cháu nhé, cháu nhìn giúp cho!"
| Ngăn đen ba mũ nhỏ to,
| trao nhầm chiếc lớn, tối mò như đêm.
|
| Ông cao, chiếc nhỏ nằm êm
| như hòn sỏi đặt trên thềm nhà ai.
:::

Sai ở đâu vậy? Lần này thứ tự không có lỗi, vì chỉ có một bước. Ngăn kệ chỉ biết màu, không biết cỡ mũ, cũng không biết chủ mũ là ai. Những điều ấy đã mất ngay khi ba chiếc mũ được xếp chung một ngăn, và khéo đến mấy cũng không lấy lại được.

Ngăn trắng thì hỏng kiểu khác. Nếu có người hỏi mũ nào thuộc ngăn ấy, ta chẳng có gì để trả lời.

| Lỗi | Câu hỏi | Trả lời được gì | Quy tắc đã làm mất gì |
|---|---|---|---|
| ngăn chung | mũ ở đây của ai? | quá nhiều câu trả lời | chiếc nào trong ba chiếc |
| ngăn trống | mũ ở đây của ai? | không có câu trả lời | không mất gì: ta đang hỏi một thứ chưa hề có |

## Không móc nào chung, không móc nào trống

Alice đặt hai chuyện cạnh nhau: áo của ông Loxenn thì có đường về, còn mũ của Oliver thì không. Ở mục 5.4 có hai điều ước, không móc nào chung và không móc nào trống. Lúc ấy chúng chỉ là điều ước cho đẹp. Bây giờ mới thấy chúng dùng để làm gì.

Giả sử cả hai điều đều đúng. Khi đó mỗi cái móc có đúng một chiếc áo. Câu hỏi "áo nào treo ở đây?" có đúng một câu trả lời cho mỗi móc, và một hàm chỉ cần có thế. Hàm này dẫn về, và cả hai vòng đều kết thúc ở chỗ xuất phát.

Bây giờ xét chiều ngược lại. Giả sử có người biết một đường về mà cả hai vòng đều đúng. Có thể có hai chiếc áo chung một móc không? Đường về bắt đầu từ cái móc và chỉ trả lại một chiếc áo. Cả hai chiếc khi về đều hóa thành chiếc ấy, nên với một trong hai chiếc thì vòng đi về đã sai. Có thể có móc trống không? Đường về đưa móc ấy tới một chiếc áo nào đó, và chiếc áo này phải dẫn trở lại đúng cái móc. Vậy là ở đó có áo treo.

Thế nên một quy tắc đọc ngược được khi không móc nào chung và không móc nào trống, và chỉ khi đó mà thôi.

![Hình 3. Nếu hai chiếc áo chung một móc thì một chiếc về nhà thành chiếc kia. Nếu một móc trống thì đường về của móc ấy kết thúc ở móc khác.](figs/03-vi.svg)

Lại nữa, không bao giờ có hơn một đường về. Nếu hai người giữ áo đều biết đường về đúng, hãy đưa họ đến cùng một cái móc. Ở đó có đúng một chiếc áo, và cả hai đều phải gọi tên chiếc áo ấy.

## Một nửa đường về

Ông Loxenn đã gỡ được chiếc mũ khỏi đầu ông khách. Ông bảo rằng quy tắc hỏng vẫn dùng được, miễn là ta biết vòng nào trong hai vòng đi về còn đúng.

Xét một thanh treo có móc trống mà không có móc chung. Ở đây vẫn cứu được đường về của áo. Mỗi móc có áo thì trả về chiếc áo ấy. Móc trống cũng phải trả lời, vì đường về là một hàm, mà hàm thì phải có câu trả lời cho mọi móc. Vậy cứ để móc ấy trả về một chiếc áo tùy ý, chẳng hạn chiếc màu đỏ. Câu trả lời ấy chẳng hại gì, vì không chiếc áo nào dẫn tới móc đó. Chỉ cần có ít nhất một chiếc áo, nếu không thì lấy gì mà trả.

Bây giờ xét một cái kệ không có ngăn trống, nhưng có ngăn chứa nhiều mũ. Ở đây vẫn cứu được đường về của ngăn. Với mỗi ngăn, ta chọn một chiếc mũ, chọn một lần rồi giữ nguyên. Đi từ ngăn tới chiếc mũ được chọn rồi trở lại, ta về đúng ngăn cũ. Những chiếc mũ không được chọn thì không về được.

| Lỗi của quy tắc | Cách cứu | Vòng đúng | Vòng sai |
|---|---|---|---|
| có móc trống, không có móc chung | cho móc trống trả về một chiếc áo tùy ý | áo, móc, áo | móc, áo, móc |
| có ngăn chung, không có ngăn trống | chọn cho mỗi ngăn một chiếc mũ | ngăn, mũ, ngăn | mũ, ngăn, mũ |

![Hình 4. Hai cách cứu. Bên trái, móc 3 trống trả về một chiếc áo tùy ý, ở đây là áo đỏ, và cả hai chiếc áo vẫn về được nhà. Bên phải, ta chọn một chiếc mũ cho ngăn.](figs/04-vi.svg)

"Chọn cho mỗi ngăn một chiếc mũ" nghe vô hại, và với bốn ngăn thì vô hại thật. Nhưng với vô số ngăn mà không có quy tắc chọn nào thì điều đó không suy ra được từ những quy tắc cơ bản khác về tập hợp. Người ta phải thêm vào thành một quy tắc riêng, gọi là **tiên đề chọn**. Ở đây ta tạm tin điều này.

## Bình phương và căn bậc hai

Giáo sư Abel viết $\sqrt{(-3)^2}$ vào mặt sau tấm vé và hỏi căn bậc hai có phải là đường về của phép bình phương không. Oliver tin là phải. Bình phương được 9, căn của 9 là 3. Âm ba đi vào mà ba đi ra.

Đến lúc này thì cậu hiểu vì sao. Hai số $-3$ và $3$ có chung giá trị 9. Trên mọi số thực, phép bình phương không đọc ngược được. Nếu ở cả hai phía ta chỉ nhận các số từ 0 trở lên thì không còn giá trị chung, cũng không còn giá trị nào bị bỏ sót, và căn bậc hai là hàm ngược.

![Hình 5. Phép bình phương từ 0 trở lên và hàm ngược của nó, căn bậc hai. Mỗi điểm (a, b) của đường này ứng với điểm (b, a) của đường kia, ở phía bên kia nét đứt.](figs/05-vi.svg)

Trên hình vẽ, đường về là một tấm gương. Nếu $a$ dẫn tới $b$ thì $b$ dẫn về $a$, nên điểm $(a,b)$ trở thành $(b,a)$. Hai số đổi chỗ cho nhau, và bức hình được gập theo đường thẳng $y=x$.

Người đọc nhiệt kế của nước khác cũng phải đi ngược. Từ độ C sang độ F, ta nhân với 1,8 rồi cộng 32. Vậy gặp 68 độ F thì trước hết bớt 32, còn 36, rồi chia cho 1,8. Được 20 độ C, một buổi tối dễ chịu. Còn bức ảnh bị thu nhỏ bằng cách bỏ bớt chi tiết thì giống ngăn kệ màu đen. Hai bức ảnh khác nhau một chút có thể cho cùng một tệp nhỏ, và khi ấy không chương trình nào biết ban đầu là bức nào.

## Con đường đã đi

![Hình 6. Cách tìm đường về, và khi nào thì có đường về.](figs/06-vi.svg)

::: {.verse}
**Đường về**

| Sáng ra tất trước giày sau,
| tối về đảo lại: giày đầu, tất theo.
| Móc nào đúng một áo treo,
| đường về mở sẵn, vèo vèo là xong.
|
| Móc chung hai áo thì không,
| móc đâu còn nhớ áo ông nào rồi.
:::

Nửa đêm, áo đã về hết, và ông khách nhỏ người cũng có mũ, vì ông đã đội thử cả ba chiếc. Thanh treo dài trống trơn, 240 cái móc từ cửa ra vào đến bếp lò. Ông Loxenn cầm khăn lau dọc theo thanh, đến cái móc cuối cùng thì dừng. Ngày mai một bác thợ sẽ đến làm thanh treo mới cho tiền sảnh. Nếu một hàng móc không có cái cuối cùng thì sao nhỉ?

## Bí mật toán học

Ký hiệu $f^{-1}$ có hai cách dùng, và ta phải nhìn xem đứng sau nó là gì. Với một tập hợp, $f^{-1}(T)$ là tạo ảnh ở mục 5.2, và hàm nào cũng có. Với một phần tử, $f^{-1}(b)$ là giá trị của hàm ngược, và chỉ có khi $f$ là song ánh. Đó không bao giờ là phân số $\frac1{f(b)}$. Hàm $\mathrm{id}_A$ là hàm đồng nhất ở mục 5.3, để mỗi phần tử của $A$ đứng yên tại chỗ.

> **Hàm ngược.** Cho $f:A\to B$. Hàm $g:B\to A$ là hàm ngược của $f$ nếu $g\circ f=\mathrm{id}_A$ và $f\circ g=\mathrm{id}_B$. Nói bằng lời: $g(f(a))=a$ với mọi $a\in A$, và $f(g(b))=b$ với mọi $b\in B$. Có nhiều nhất một hàm ngược, ký hiệu là $f^{-1}$.
>
> **Khi nào tồn tại.** Hàm $f$ có hàm ngược khi và chỉ khi $f$ là song ánh. Khi đó $f^{-1}(b)$ là phần tử $a\in A$ duy nhất có $f(a)=b$.
>
> **Nhiều nhất một.** Nếu $g$ và $k$ đều là hàm ngược của $f$ thì với mọi $b\in B$ ta có $g(b)=g(f(k(b)))=k(b)$. Bước đầu dùng $b=f(k(b))$, bước sau dùng việc $g$ gỡ $f$.
>
> **Thứ tự đảo lại.** Nếu $f:A\to B$ và $g:B\to C$ là song ánh thì $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$.
>
> **Chỉ một phía.** Nếu có $g:B\to A$ với $g\circ f=\mathrm{id}_A$ thì $f$ là đơn ánh. Nếu có $k:B\to A$ với $f\circ k=\mathrm{id}_B$ thì $f$ là toàn ánh. Ngược lại, nếu $f$ là đơn ánh và $A$ khác rỗng thì có một hàm $g$ như thế. Nếu $f$ là toàn ánh thì có một hàm $k$ như thế. Khi $B$ vô hạn, khẳng định cuối này cần đến tiên đề chọn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm ngược | Ông Loxenn đứng ở móc mà gọi số vé | Để đọc ngược một quy tắc |
| Gỡ bước cuối trước | Giày và tất | Để quay lại sau nhiều bước |
| Móc chung | Ba chiếc mũ đen trong một ngăn | Để thấy quy tắc đã làm mất điều gì |
| Móc trống | Ngăn kệ màu trắng | Để thấy chỗ nào chưa có gì được treo |
| Hai vòng đi về | Vé, móc, vé, và móc, vé, móc | Để kiểm tra một đường về |

## Thử nghĩ xem

1. Hãy tìm hàm ngược của $f(x)=5-2x$ trên tập số thực và kiểm tra cả hai vòng.
2. Một danh sách cho biết mỗi ngày trong năm là thứ mấy. Danh sách ấy có đọc ngược được không? Điều gì bị mất?
3. Áo A treo ở móc 1, áo B treo ở móc 3, móc 2 trống. Có bao nhiêu đường về mà áo nào cũng về được nhà?

::: {.answers}
**Lời giải.** 1. Từ $b=5-2x$ suy ra $2x=5-b$, nên $f^{-1}(b)=\frac{5-b}2$. Đi rồi về: $\frac{5-(5-2x)}2=x$. Về rồi đi: $5-2\cdot\frac{5-b}2=b$. 2. Không. Trong năm có hơn năm mươi ngày thứ Hai, và chữ "thứ Hai" không cho biết đó là ngày nào. Thứ bị mất là ngày tháng. Không thứ nào trong tuần bị trống, nên ta có thể chọn cho mỗi thứ một ngày và được một nửa đường về. 3. Hai. Móc 1 phải trả về A, móc 3 phải trả về B. Móc 2 thì tự do, trả về A hay B đều được.
:::

## Ghi chú lịch sử

**Buổi chiều mọi mật khẩu hiện ra.** Năm 1966, ở Viện Công nghệ Massachusetts, một người quản trị sửa hai tệp của một chiếc máy tính lớn dùng chung trong cùng một lúc, và hai tệp bị lẫn vào nhau. Từ lúc đó, ai đăng nhập cũng được chào bằng danh sách mọi mật khẩu. Khi ấy là năm giờ chiều thứ Sáu. Một người dùng nhận ra và cố ý làm cho máy ngừng chạy, rồi mọi mật khẩu phải thay hết. Về sau người ta lưu mật khẩu dưới dạng đã biến đổi, theo một quy tắc đi xuôi thì nhanh mà chưa ai biết cách đi ngược. Khi có người gõ mật khẩu, máy dùng lại quy tắc ấy rồi so sánh. Mật khẩu yếu thì vẫn chưa an toàn, vì kẻ khác cũng có thể đem quy tắc ấy thử với mọi từ thông dụng rồi so sánh.

*Nguồn: T. Van Vleck, "The IBM 7094 and CTSS", multicians.org.*

**Ba chữ cái cho một viên gạch.** Tế bào sống đọc bản thiết kế của mình theo từng nhóm ba chữ cái, gọi là bộ ba mã hóa. Có 64 bộ ba. Ba bộ là dấu dừng, còn 61 bộ gọi tên các axit amin, những viên gạch xây nên protein. Nhưng axit amin thì chỉ có 20 loại. Vậy đây là một hàm có nhiều móc chung: từ bộ ba luôn tìm được axit amin, còn từ axit amin thì nhiều khi không biết đã là bộ ba nào. Năm 1956, Francis Crick ghi trong sổ tay về protein và thông tin: "Một khi thông tin đã vào trong protein thì không ra lại được nữa."

*Nguồn: National Human Genome Research Institute, Talking Glossary, mục "Codon" và "Amino Acids"; M. Cobb, "60 years ago, Francis Crick changed the logic of biology", PLOS Biology, 2017.*
