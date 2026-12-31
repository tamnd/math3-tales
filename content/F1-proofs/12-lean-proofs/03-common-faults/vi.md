---
title: Sáu cách ngã khỏi cầu
form: 2
quote: "Nhặt được dưới mương: mười một chiếc mũ, chiếc nào cũng chắc như đinh đóng cột."
by: "Sổ đồ thất lạc của người gác cổng"
---

Người gác cổng bảo cứ lồng trang giấy của mình vào cái khung gỗ ở đầu cầu bên này, và chiếc cầu tự dựng lên từ những gì ta đã viết. Mỗi dòng thành một tấm ván. Dòng nào đứng trên một cái gì đó thì tấm ván nằm chắc. Dòng nào không đứng trên cái gì cả thì tấm ván trông vẫn y như thế, cho tới lúc có người đặt chân lên. Ông giảng điều ấy vào buổi tối đầu tiên, ở phía sau nhà gác, trong khi Oliver đang cởi áo khoác.

Con mương không sâu, nhưng ướt. Bờ bên này tên là *điều đã cho*. Bờ bên kia tên là *khẳng định*. Một chứng minh ổn thỏa đưa ta từ bờ này sang bờ kia, và tối hôm ấy hai bờ thuộc về bổ đề: đã cho là $n^2$ chẵn, còn khẳng định là $n$ chẵn.

![Hình 1. Chiếc cầu nhỏ. Cầu bắt đầu ở điều đã cho, kết thúc ở khẳng định, và tấm ván nào cũng nằm trên tấm trước đó.](figs/01-vi.svg)

Trang giấy buổi chiều đang nằm trong túi Alice. Nhưng Oliver thấy chứng minh trong đó đi vòng qua các số lẻ thì xa quá, thế nào cũng phải có đường ngắn hơn. Cậu đã viết ra ba đường.

## Ba trang của Oliver

Trang thứ nhất viết: *Gọi n là số chẵn. Khi đó n = 2k, với k là một số tự nhiên. Vậy n² = 4k², và đây là số chẵn.*

Dòng nào cũng đúng. Những tấm ván trông rất đẹp. Tới khi đặt chân lên tấm đầu tiên, cậu mới thấy chúng được đóng đinh vào bờ bên kia. Ai đứng bên ấy thì muốn đi ra bao xa cũng được. Còn ở bên này, tấm ván cuối cùng lơ lửng giữa không trung, cậu vừa đặt chân là bật ngửa lên như cái thìa. Thế là đi tong đôi tất khô thứ nhất trong ba đôi cậu có.

Hỏng ở đâu? Người ta hỏi cậu đường đi từ "$n^2$ chẵn" tới "$n$ chẵn". Cậu lại làm đường từ "$n$ chẵn" tới "$n^2$ chẵn". Đó là **mệnh đề đảo**, vẫn con đường ấy nhưng theo chiều ngược lại, và đó là một khẳng định khác. Alice đem trang của cậu ra thử với số $4$ thay cho số $2$. Nếu $n$ chia hết cho $4$ thì $n^2$ chia hết cho $4$: điều này đúng, và trang giấy chứng minh được chẳng khó khăn gì. Nhưng đường về thì bị chặn, vì $36$ chia hết cho $4$ mà $6$ không chia hết cho $4$.

![Hình 2. Trang thứ nhất của Oliver. Cầu thì tốt, nhưng bắt đầu nhầm bờ.](figs/02-vi.svg)

Lỗi này có một người anh em họ. Người ta bắt đầu ngay từ khẳng định, biến đổi một hồi thì được một điều đúng, và thế là yên tâm. Nhưng từ điều sai cũng rất hay đi tới được điều đúng. Từ $-1=1$, bình phương hai vế, ta được $1=1$.

Trang thứ hai dài hơn. Trang này nói rằng $4$, $16$, $36$ và $64$ là những bình phương chẵn, chúng là bình phương của $2$, $4$, $6$ và $8$, và mấy số này đều chẵn. Cứ thế suốt bốn mươi dòng. Bây giờ dưới mương không có ván mà có những hòn đá, hòn nào cũng vững. Oliver bước qua đủ bốn mươi hòn. Sau hòn cuối cùng là nước, và chẳng thấy bờ bên kia đâu, vì các số thì không hết.

Thử bốn mươi số thì chẳng nói được gì về số tiếp theo, điều ấy cậu đã nghe từ buổi sáng. Bây giờ cậu có thêm đôi tất ướt để nhớ. Người gác cổng kể cho cậu nghe về một hàng đá khác. Lấy $n^2+n+41$, lần lượt thay $n$ bằng $0$, $1$, $2$ và tiếp nữa, rồi mỗi lần lại hỏi có ra **số nguyên tố** không, tức là số lớn hơn $1$ và chỉ có hai ước là $1$ và chính nó.

| $n$ | $n^2+n+41$ | Có phải số nguyên tố không? |
|---:|---:|---|
| 0 | 41 | phải |
| 1 | 43 | phải |
| 2 | 47 | phải |
| 3 | 53 | phải |
| tới 39 | 1601 | tất cả đều phải |
| 40 | 1681 | không, $41\cdot41$ |

Bốn mươi hòn đá đứng vững, hòn tiếp theo thì vỡ. Với $n=40$ ta có $40\cdot40+40+41$, tức là $40\cdot41+41$, cũng là $41\cdot41$. Một ví dụ đủ xô đổ một khẳng định về mọi số. Muốn dùng ví dụ để đỡ một khẳng định như thế thì chỉ có một cách: số trường hợp phải hữu hạn, và ta đã thử không sót trường hợp nào. (Khẳng định rằng có một số nào đó thì khác. Ở đấy một ví dụ là đủ.)

![Hình 3. Hai hàng đá. Sau hòn cuối trong bốn mươi bình phương của Oliver là nước. Ở hàng của người gác cổng, bốn mươi hòn đứng vững, còn hòn mang số 40 thì vỡ.](figs/03-vi.svg)

Trang thứ ba lại ngắn, và lần này Oliver chắc chắn lắm. *Nếu n² chẵn thì n chẵn, vì n nhân n chỉ chẵn khi n chẵn.*

Lần này có hai tấm ván treo giữa mương, tấm nọ gác lên tấm kia. Không tấm nào chạm bờ. Khi không có ai thì chúng đỡ nhau rất ổn, và rồi Oliver bước lên. Sau chữ "vì" chính là khẳng định ban đầu, chỉ thay bộ quần áo khác. Nói rằng $n\cdot n$ chỉ chẵn khi $n$ chẵn cũng là nói rằng nếu $n^2$ chẵn thì $n$ chẵn. Đây là một **vòng tròn**, còn gọi là lập luận luẩn quẩn. Vòng tròn ngắn thì dễ thấy. Ở vòng tròn dài, từ khẳng định tới chỗ gặp lại có khi cách nhau nhiều trang, nên phải lần theo từng chữ "vì" cho tới khi chạm được vào bờ.

![Hình 4. Một vòng tròn. Tấm nọ gác lên tấm kia, và không tấm nào nằm trên bờ.](figs/04-vi.svg)

## Ba chiếc mũ dưới mương

Oliver ngồi trên bờ, chân xỏ đôi dép lê của người gác cổng. Người gác cổng bê ra chiếc hộp đựng mũ thất lạc. Trước đây đã có nhiều người qua lối này, và nhiều người cất trang giấy của mình ngay trong mũ.

Trong chiếc mũ cao có câu: *Nếu x nhỏ hơn y thì x² nhỏ hơn y².* Với $2$ và $5$ thì đúng, với $0$ và $7$ cũng đúng. Với $-3$ và $1$ thì sai, vì $9$ lớn hơn $1$. Trang giấy ấy đã nhân hai vế của $x<y$ với $x$, cứ như dấu $<$ lúc nào cũng giữ nguyên. Nhưng nhân với số âm thì bất đẳng thức đổi chiều: nhân $-3<1$ với $-3$, ta được $9>-3$. Người chủ chiếc mũ có nghĩ tới các số, nhưng chỉ nghĩ tới những số ông ấy thích. Đó là lỗi **bỏ sót trường hợp**. Hầu như lần nào cũng chỉ có mấy gương mặt quen bị bỏ sót: số $0$, số $1$, số âm, số nguyên tố $2$, chiếc hộp chẳng có gì bên trong.

![Hình 5. Trường hợp bị bỏ sót. Bên phải số 0, thứ tự giữ nguyên. Số -3 thì rơi xuống quá chỗ của số 1.](figs/05-vi.svg)

Trong chiếc mũ thứ hai là một khẳng định đội vương miện: *Có một số lớn hơn mọi số.* Rồi tới chứng minh: *Lấy một số n bất kỳ. Khi đó n + 1 lớn hơn.* Câu này đúng, nhưng như thế là mỗi số có riêng một số lớn hơn mình. Khẳng định lại đòi một số duy nhất dùng cho tất cả, và số ấy sẽ phải lớn hơn cả chính mình. Người gác cổng không cãi. Ông chỉ vào chiếc hộp. Với mỗi cái đầu trong vương quốc đều có một chiếc mũ vừa, vậy mà không có chiếc mũ nào vừa mọi cái đầu. Vẫn những chữ ấy, chỉ khác thứ tự. Chương 2 đã nói về điều này: "mỗi người có một cái" hứa ít hơn "có một cái cho mọi người".

![Hình 6. Bốn cái đầu và bốn chiếc mũ. Đầu nào cũng có mũ của mình. Không chiếc mũ nào vừa mọi đầu.](figs/06-vi.svg)

Chiếc mũ cuối cùng nhỏ xíu, và trang giấy bên trong chứng minh rằng $2=1$. *Cho a = b. Khi đó a² = ab. Bớt b² ở cả hai vế: a² − b² = ab − b². Viết mỗi vế thành một tích: (a + b)(a − b) = b(a − b). Giản ước a − b. Vậy a + b = b. Với b = 1, ta được 2 = 1.*

Hai tích ấy viết đúng. Nhân $(a+b)(a-b)$ ra, ta được $a^2-ab+ab-b^2$, tức là $a^2-b^2$. Vậy nên Alice dắt một ví dụ đi dọc trang giấy như ở truyện 12.1, và cô chọn $a=b=3$. Dòng ngay trước bước cuối nói $6\cdot0=3\cdot0$, đúng. Dòng tiếp theo nói $6=3$. Vậy tấm ván gãy ở chữ *giản ước*. Giản ước tức là chia, mà ở đây chia cho $a-b$, tức là chia cho $0$. Mấy chữ cái đã che số $0$ ấy rất khéo.

![Hình 7. Bước bị gãy, với a = b = 3. Hai vế đều bằng 0, và từ đó chẳng suy ra được gì về 6 và 3.](figs/07-vi.svg)

::: {.verse}
**Chiếc hộp đựng mũ**

| Người đi từ cuối lại,
| Người thử vài số đầu,
| Người dựa vào chính mình,
| Cả ba chẳng qua cầu.
|
| Kẻ quên mất số âm,
| Kẻ đổi sau thành trước,
| Kẻ đem chia cho 0,
| Ùm! Mũ bơi trong nước.
|
| Đừng vội cười người ướt,
| Mũ ấy bạn đội vừa.
| Muốn qua mương khô ráo,
| Hỏi đủ sáu câu chưa?
:::

## Sáu câu hỏi

Ba đôi tất của Oliver phơi thành hàng trên hàng rào. Cậu lập một danh sách, ghi lại mỗi đôi tất đã dạy mình điều gì, rồi thêm ba chiếc mũ ở dưới.

| Lỗi | Trang giấy làm gì | Hãy hỏi trang giấy của mình |
|---|---|---|
| Mệnh đề đảo | Bắt đầu từ khẳng định, hoặc chứng minh chiều ngược lại | Tôi có bắt đầu từ điều đã cho không? |
| Ví dụ | Thử vài trường hợp trong vô số trường hợp | Tôi nói về một $n$ bất kỳ hay chỉ về vài số? |
| Vòng tròn | Dùng khẳng định để chứng minh khẳng định | Mỗi chữ "vì" có dẫn về tới bờ không? |
| Bỏ sót trường hợp | Quên số $0$, số âm, số nguyên tố $2$ | Có những loại nào, và mỗi loại nằm ở đâu? |
| Đổi thứ tự | Mỗi người có một cái, lại bảo là một cái cho mọi người | Thứ tôi chọn phụ thuộc vào cái gì? |
| Chia cho $0$ | Giản ước một số có thể bằng $0$ | Vì sao số ấy khác $0$? |

Cũng phải nói đỡ cho mấy trang giấy ướt một câu. Chứng minh có lỗi không có nghĩa là khẳng định sai. Cả ba trang của Oliver đều viết về bổ đề, mà bổ đề thì đúng. Cầu gãy không có nghĩa là bên kia không có bờ. Muốn chỉ ra một khẳng định là sai thì cần một trường hợp làm khẳng định ấy hỏng, như $-3$ và $1$ với chiếc mũ cao.

Rồi Alice lấy trang giấy buổi chiều trong túi ra, và trước hết hai bạn hỏi trang ấy đủ sáu câu. Trang giấy bắt đầu từ một phân số được giả sử là có bình phương bằng $2$, còn trong bổ đề thì bắt đầu từ một số $n$ lẻ. Trang giấy nói về bất kỳ số nào như thế. Bổ đề được chứng minh mà không nhờ tới khẳng định. Số tự nhiên nào cũng chẵn hoặc lẻ, không có loại thứ ba. Phân số thì có thể mang dấu trừ, và trang giấy có nói vì sao bỏ được dấu ấy. Số $c$ được chọn sau $a$, và chỉ cho số $a$ ấy. Và trang giấy có nói rằng $b$ khác $0$.

Cô lồng trang giấy vào khung, và những tấm ván hiện ra. Cô đi trước, rồi tới con mèo, rồi tới Oliver xỏ dép lê.

## Con đường đã đi

![Hình 8. Sáu cách ngã khỏi cầu.](figs/08-vi.svg)

Từ bên kia mương, hai bạn nhìn thấy bức tường sau của nhà gác, và trên tường có một ô cửa rất nhỏ, bên trong sáng đèn. Oliver hỏi bây giờ đã đem trang giấy cho cánh cổng xem được chưa.

Người gác cổng bảo rằng cánh cổng không tự đọc. Đọc giúp cổng là một người thư ký ngồi sau ô cửa nhỏ, và gặp phấn hay gặp giấy thì người thư ký đều nói không, vì chẳng biết những chữ người ta vẫn dùng. Câu "đúng rồi" người thư ký đã nghe nhiều lần không ai đếm xuể, cả câu "dễ mà" cũng vậy, mà chưa bao giờ hiểu câu nào. Làm sao nói chữ "vậy" với một người đọc như thế? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Sáu lỗi hay gặp.** Giả sử khẳng định là "nếu $P$ thì $Q$".
>
> 1. *Mệnh đề đảo.* Chứng minh bắt đầu từ $Q$ và đi tới $P$, hoặc bắt đầu từ khẳng định và đi tới một điều đúng.
> 2. *Ví dụ.* Chỉ kiểm tra vài trường hợp, trong khi khẳng định nói về mọi trường hợp.
> 3. *Vòng tròn.* Chứng minh dùng tới khẳng định, hoặc dùng một điều được chứng minh nhờ khẳng định.
> 4. *Bỏ sót trường hợp.* Các trường hợp gộp lại chưa đủ hết.
> 5. *Thứ tự các lượng từ.* Từ $\forall x\,\exists y$ không được suy ra $\exists y\,\forall x$.
> 6. *Chia cho $0$.* Từ $xz=yz$ chỉ suy ra $x=y$ khi $z\neq0$.
>
> Tìm thấy lỗi là biết chứng minh ấy chưa phải là chứng minh. Tìm thấy một **phản ví dụ** là biết khẳng định sai.

Cách đọc các ký hiệu: $\forall x\,\exists y$ đọc là "với mọi $x$ có một $y$", và $y$ ấy có thể thay đổi theo $x$. $\exists y\,\forall x$ đọc là "có một $y$ dùng cho mọi $x$". Dấu $\neq$ đọc là "khác".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mệnh đề đảo | Chiếc cầu bắt đầu từ bờ bên kia | Nhớ bắt đầu từ điều đã cho |
| Ví dụ | Bốn mươi hòn đá mà không có bờ | Không coi phép thử là chứng minh |
| Vòng tròn | Hai tấm ván gác lên nhau | Lần theo từng lý do về tới bờ |
| Bỏ sót trường hợp | Số $-3$ rơi xuống quá chỗ của số $1$ | Ghi ra hết các loại trước đã |
| Đổi thứ tự | Đầu nào cũng có mũ, không mũ nào vừa mọi đầu | Hỏi xem một thứ phụ thuộc vào cái gì |
| Chia cho $0$ | Sáu lần $0$ bằng ba lần $0$ | Nói rõ vì sao một số khác $0$ |

## Thử nghĩ xem

1. "Số nguyên tố nào cũng lẻ, vì số chẵn $2k$ chia hết cho $2$ nên không phải số nguyên tố." Khẳng định này sai. Trường hợp nào bị bỏ sót?
2. "$x^2=4x$. Chia cho $x$. Vậy $x=4$." Trang giấy đã đánh mất cái gì, và viết thế nào cho khỏi lỗi?
3. "Mỗi ổ khóa trong thị trấn có một chiếc chìa mở được, vậy có một chiếc chìa mở được mọi ổ khóa." Đây là lỗi nào? Hãy vẽ hai ổ khóa và hai chiếc chìa cho thấy lỗi ấy.

::: {.answers}
**Lời giải.** 1. Trường hợp $2k=2$. Số $2$ chia hết cho $2$ mà vẫn là số nguyên tố, vì số nguyên tố được phép chia hết cho chính mình. 2. Trang giấy đánh mất $x=0$, khi ấy hai vế đều bằng $0$. Hãy viết: hoặc $x=0$, hoặc $x\neq0$ và khi đó $x=4$. Vậy có hai nghiệm là $0$ và $4$. 3. Các lượng từ bị đổi thứ tự. Chìa $1$ chỉ mở được ổ $1$, chìa $2$ chỉ mở được ổ $2$. Ổ nào cũng có chìa của mình, mà không chìa nào mở được cả hai.
:::

## Ghi chú lịch sử

**Mười một năm chưa ai ngã.** Cần bao nhiêu màu để tô bản đồ sao cho hai nước giáp nhau luôn khác màu? Năm 1879, Alfred Kempe công bố một chứng minh rằng bốn màu là đủ. Năm 1890, Percy Heawood chỉ ra trong đó có lỗi. Chính Kempe báo cho Hội Toán học London về chỗ sai ấy và nói rằng ông không sửa được. Khẳng định không vì thế mà bị bác bỏ: Heawood tìm thấy một lỗ hổng trong chứng minh, chứ không tìm thấy bản đồ nào cần tới năm màu. Cũng trong bài báo ấy, ông chứng minh rằng năm màu thì luôn đủ. Khẳng định về bốn màu được Kenneth Appel và Wolfgang Haken chứng minh năm 1976, với khoảng 1200 giờ máy tính.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "The four colour theorem" và "Percy John Heawood".*
