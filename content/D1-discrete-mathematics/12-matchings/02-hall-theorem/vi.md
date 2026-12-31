---
title: Ba người, hai việc
form: 2
quote: "Tôi biết một nghề. Chưa ai bảo tôi phải biết thêm nghề thứ hai."
by: "Cô làm vườn"
---

Sáng thứ Ba, có ba người ngồi chung một chiếc ghế băng ngắn trong đại sảnh, và không ai chịu nhích sang bên. Bác thợ rèn, cô làm vườn và chú thủy thủ đã đọc dòng chữ của bác thư ký về bốn người lính gác. Cả ba đều thấy câu ấy hay, có điều đó là câu nói về lính gác.

"Thế còn chúng tôi thì sao?" chú thủy thủ hỏi.

Cô bé Alice nhìn chiếc ghế băng, rồi nhìn tấm bảng. Cô lấy tay che bác thợ bánh và anh nhạc công, chỉ để lại ba người này. Bác thợ rèn biết thắp đèn và treo cờ. Cô làm vườn biết thắp đèn. Chú thủy thủ biết thắp đèn và treo cờ. Alice lần ngón tay theo từng dải ruy băng của họ, và dải nào cũng dẫn tới đúng hai tấm thẻ ấy.

## Một lý do không cần mũ sắt

Ba người ngồi đó, cả thảy biết hai việc. Chẳng cần thử cách nào cũng biết chuyện sẽ ra sao. Nếu mỗi người có một việc riêng thì phải có ba việc khác nhau, mà họ chỉ biết có hai. Thế nào cũng có một người ngồi lại trên ghế.

![Hình 1. Mọi dải ruy băng của ba người trên ghế băng đều dẫn tới hai việc.](figs/01-vi.svg)

Bác thư ký mừng lắm. Lý do này viết vừa một dòng, lại không phải trả tiền giờ cho ai. *Ba người, hai việc.*

Nhưng làm sao tìm ra một nhóm như thế? Oliver có một ý đỡ tốn công. Trước hết xem từng người một, có biết việc nào không. Sau đó xem cả danh sách, tất cả gộp lại có biết đủ số việc không. Nếu cả hai điều đều ổn thì sẽ chia được việc.

| Nhóm trong danh sách thứ Hai | Những việc cả nhóm biết | Có đủ không? |
| --- | --- | --- |
| từng người một | ít nhất một việc | đủ |
| cả năm người | đèn, súp, cờ, ghế, cổng | đủ, năm người năm việc |
| cô làm vườn, chú thủy thủ | đèn, cờ | đủ, hai người hai việc |
| bác thợ rèn, cô làm vườn, chú thủy thủ | đèn, cờ | thiếu, ba người hai việc |

Từng người một thì ổn, cả danh sách cũng ổn. Chỗ vướng lại nằm ở khoảng giữa, trong một nhóm ba người. Vậy phải xem *mọi* nhóm, nhóm nhỏ, nhóm lớn và cả những nhóm ở giữa. Với năm người thì có $2^5-1=31$ nhóm, vì mỗi người hoặc ở trong nhóm hoặc không, còn nhóm không có ai thì khỏi phải xem.

## Chú thủy thủ học thêm một việc

Chú thủy thủ không phải hạng người chịu ngồi yên trên ghế. Chú bước ra ngoài, rồi người ta nghe một tiếng rầm, thêm một tiếng rầm nữa, rồi một hồi kéo lê ken két. Một giờ sau chú quay lại và bảo rằng bây giờ chú biết xếp ghế.

Alice căng thêm một dải ruy băng từ chú thủy thủ sang thẻ ghế. Oliver mím môi xem lại từ đầu đủ 31 nhóm. Lần này không nhóm nào thiếu việc. Nhưng có những nhóm không dư lấy một việc nào. Chúng vừa khít.

| Nhóm vừa khít | Số người | Những việc cả nhóm biết |
| --- | --- | --- |
| cô làm vườn | 1 | đèn |
| thêm bác thợ rèn | 2 | thêm cờ |
| thêm chú thủy thủ | 3 | thêm ghế |
| thêm bác thợ bánh | 4 | thêm súp |
| thêm anh nhạc công | 5 | thêm cổng |

Cứ nhìn các nhóm ấy là gần như biết phải chia thế nào. Cô làm vườn nhận đèn, vì cô chỉ biết có thế. Đèn mất rồi nên bác thợ rèn nhận cờ, chú thủy thủ nhận ghế, bác thợ bánh nhận súp. Anh nhạc công thì còn cái cổng. Cả năm người đều có việc, và không có cách chia nào khác.

![Hình 2. Danh sách thứ Ba xếp theo thứ tự mới. Tính từ trên xuống, nhóm nào cũng vừa khít.](figs/02-vi.svg)

Bác thư ký với lấy con dấu VIỆC NÀY ĐÃ XONG, rồi dừng tay. Bác nghĩ đến tất cả những danh sách sẽ còn đến sau danh sách này. Một nhóm thiếu việc là một vật cản, và ta nhìn thấy được. Nhưng biết đâu còn những vật cản khác, không ai nhìn thấy? Khi ấy sẽ có ngày bác ngồi trước một danh sách không có nhóm nào thiếu, vậy mà vẫn không chia nổi việc. Bác sẽ chẳng có lý do nào để ghi, và cứ phải ngồi nhìn danh sách ấy cho đến lúc về hưu.

Vậy câu hỏi của ngày thứ Ba là: *nếu không nhóm nào thiếu việc, có phải bao giờ ai cũng có việc không?*

## Nhóm nào cũng dư một việc

Giáo sư Abel bảo rằng với một danh sách dài thì ông chưa biết làm thế nào. Nhưng danh sách chỉ có một người thì dễ. Một người mà không thiếu việc thì có biết một việc, và người ấy nhận việc đó. Vậy ta thử leo từ danh sách ngắn lên danh sách dài, như leo cầu thang từng bậc một trong "Vương quốc Vì Sao", cuốn nói về chứng minh. Giả sử điều ta muốn đã đúng cho mọi danh sách ngắn hơn danh sách đang có. Trong danh sách của ta không nhóm nào thiếu. Làm sao rút ngắn nó mà không làm hỏng điều ấy?

Cách đơn giản nhất là cho một người đi làm một việc người ấy biết. Ta gạch tên người ấy, và gạch luôn cả việc. Những người khác bị thiệt, nhưng thiệt bao nhiêu? Trong số việc mà mỗi nhóm của họ biết, nhiều nhất chỉ mất *một* việc, vì chỉ có một việc bị gạch.

Trước tiên hãy giả sử nhóm nào cũng dư dả, nghĩa là nhóm nào cũng biết số việc nhiều hơn số người ít nhất là một. Riêng cả danh sách thì không cần dư. Khi ấy mất một việc cũng không sao. Nhóm đã dư một việc mà mất nhiều nhất một việc thì vẫn không thiếu. Phần còn lại là một danh sách ngắn hơn, trong đó không nhóm nào thiếu. Với danh sách ngắn hơn thì ta đã biết rồi, vậy ai trong phần còn lại cũng có việc.

![Hình 3. Trường hợp thứ nhất. Một người và một việc rời đi. Mỗi nhóm khác mất nhiều nhất một việc.](figs/03-vi.svg)

Trong trường hợp này, muốn cho ai nhận việc nào người ấy biết cũng được, không sợ hỏng. Nhưng danh sách trong sảnh thì không như vậy. Cô làm vườn có dư việc nào đâu.

## Có một nhóm vừa khít

Trường hợp thứ hai là khi có một nhóm nhỏ hơn cả danh sách mà vừa khít. Chẳng hạn trong một danh sách dài có năm người, gộp lại biết đúng năm việc. Lỡ tay đem một trong năm việc ấy cho người ngoài là nhóm thiếu ngay. Vì thế phải chia cho nhóm này trước, và chỉ chia trong năm việc của nhóm. Có chia được không? Năm người ấy là một danh sách ngắn hơn, và trong đó không nhóm nào thiếu, vì trong cả danh sách không nhóm nào thiếu. Vậy là chia được. Khi ấy cả năm người có việc, và cả năm việc đều hết.

![Hình 4. Trường hợp thứ hai. Nhóm vừa khít được chia trước, trong những việc của nhóm. Những người khác nhận phần còn lại.](figs/04-vi.svg)

Thế còn những người khác? Lúc này bác thư ký nín thở, vì những người ấy rất có thể cũng biết vài việc trong năm việc đã hết. Trong số họ có nhóm nào bây giờ bị thiếu không? Giả sử có ba người mà gộp lại chỉ biết hai trong những việc còn lại. Alice cho ba người này ngồi chung với năm người lúc nãy. Tất cả là $3+5=8$ người. Họ biết những việc nào? Năm việc đã hết và hai việc còn lại, vậy là $5+2=7$. Thế thì có một nhóm tám người mà chỉ bảy việc, và nhóm ấy đã thiếu ngay từ đầu. Nhưng lúc đầu không nhóm nào thiếu cả.

![Hình 5. Nếu bây giờ có ba người bị thiếu thì lúc trước đã có tám người bị thiếu.](figs/05-vi.svg)

Đổi sang những con số khác, phép tính vẫn đúng. Hãy lấy một nhóm bất kỳ trong những người còn lại. Gộp với nhóm vừa khít thì nhóm này không thiếu, nên số việc họ biết ít nhất bằng số người của cả hai nhóm. Nhóm vừa khít chỉ góp vào đúng những việc của mình, không hơn. Vậy phần của nhóm kia vẫn còn ít nhất mỗi người một việc. Những người còn lại là một danh sách ngắn hơn, trong đó không nhóm nào thiếu, nên ai ở đó cũng có việc.

Không còn trường hợp thứ ba. Hoặc mọi nhóm nhỏ hơn đều dư ít nhất một việc, hoặc có một nhóm vừa khít. Trong cả hai trường hợp, danh sách tách ra thành những danh sách ngắn hơn, và cuối cùng mỗi danh sách chỉ còn một người với một việc. Vậy không có vật cản nào giấu mặt. Nếu một danh sách không chia được việc thì trong đó thế nào cũng có một nhóm bị thiếu, và ta chỉ tay vào được.

::: {.verse}
**Chiếc ghế băng**

| Ai mà phải ở lại sau
| Thì đừng đổ lỗi cho nhau, cho trời.
| Tìm xem có mấy người ngồi
| Góp chung số việc biết rồi vẫn khan.
| Hai người cũng chật một bàn,
| Mười người cũng chật, phải lần cho ra.
| Không băng ghế ấy trong nhà
| Thì ai cũng có việc mà, khỏi lo.
:::

Bác thư ký đóng dấu VIỆC NÀY ĐÃ XONG rồi phát cho mỗi người một mảnh giấy. Dòng chữ hôm thứ Hai bác để nguyên. Vào thứ Hai thì câu ấy đúng.

## Một danh sách khỏi phải xem

Ba mươi mốt nhóm thì chưa nhiều. Nhưng danh sách hai mươi người có $2^{20}-1=1\,048\,575$ nhóm, mà ngay cả bác thư ký cũng còn việc khác. Có loại danh sách nào khỏi phải xem từng nhóm không?

Sau bữa tiệc, năm người sẽ còn đến giúp thêm năm buổi tối. Đến lúc đó họ đã dạy nhau hết mọi việc, và bác thư ký muốn cho công bằng. Tối nào mỗi người cũng làm một trong năm việc, và không ai làm một việc hai lần. Bác đã viết sẵn hai buổi tối vào sổ, bằng mực, rồi mặt bác tái đi. Lỡ hai dòng đầu viết vụng quá, về sau không viết tiếp được thì sao?

| | Thợ bánh | Thợ rèn | Nhạc công | Làm vườn | Thủy thủ |
| --- | --- | --- | --- | --- | --- |
| Tối thứ nhất | đèn | súp | cờ | ghế | cổng |
| Tối thứ hai | cờ | đèn | ghế | cổng | súp |

Alice làm một tấm bảng mới cho tối thứ ba. Bây giờ dải ruy băng có nghĩa là người ấy *chưa* làm việc ấy. Mỗi người đã làm hai việc, nên từ mỗi người có ba dải đi ra. Mỗi việc đã có hai người làm, mỗi tối một người, nên có ba dải dẫn tới mỗi việc.

![Hình 6. Tối thứ ba. Từ mỗi người có ba dải ruy băng đi ra, tới mỗi việc cũng có ba dải. Sáu dải nét đậm của bác thợ bánh và bác thợ rèn dẫn tới bốn việc.](figs/06-vi.svg)

Bây giờ lấy một nhóm bất kỳ, chẳng hạn bốn người. Từ nhóm ấy có $4\cdot3=12$ dải đi ra. Mỗi việc nhận được nhiều nhất ba dải trong số đó. Vậy mười hai dải cần ít nhất bốn việc, và nhóm không thiếu. Nhóm to nhỏ thế nào cũng tính như vậy, nên dòng thứ ba viết được. Sau đó mỗi người và mỗi việc còn hai dải, rồi còn một dải, và phép tính ấy lại dùng được. Bác thư ký cứ việc viết tiếp bằng mực, dù mấy dòng đầu bác đã viết ra sao.

![Hình 7. Bảng phân công của bác thư ký. Dòng nào cũng viết tiếp được dòng sau, cho đến đủ năm dòng.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ chiếc ghế băng đến một quy tắc không có ngoại lệ.](figs/08-vi.svg)

Buổi chiều bác thư ký mang đến một danh sách khác. Tiệc nào xong cũng phải rửa bát, và cho việc ấy bác có bảy người với bảy việc. Oliver tìm ra chiếc ghế băng ngay, vì trong bảy người có bốn người gộp lại chỉ biết hai việc, là rửa đĩa và rửa thìa. Vậy không phải ai cũng có việc. Bác thư ký sắp đóng dấu thì Alice giữ tay áo bác lại. Bảy không được thì biết đâu sáu được, hoặc năm. Bác thư ký cần biết con số ấy, vì bác phải đặt may tạp dề. Một danh sách đã hỏng thì hỏng đến mức nào?

## Bí mật toán học

Gọi $X$ là tập hợp những người, $S$ là một nhóm bất kỳ trong đó. $N(S)$ là tập hợp mọi việc mà ít nhất một người trong $S$ biết làm.

> **Định lý Hall:** mỗi người trong $X$ nhận được một việc riêng khi và chỉ khi
>
> $$\lvert N(S)\rvert\ge\lvert S\rvert\quad\text{với mọi nhóm }S\text{ trong }X.$$
>
> **Vì sao cần:** những người trong $S$ cần $\lvert S\rvert$ việc khác nhau, và mọi việc ấy đều nằm trong $N(S)$.
>
> **Vì sao đủ, trường hợp thứ nhất:** nếu mỗi nhóm nhỏ hơn đều biết số việc nhiều hơn số người ít nhất là một, hãy cho một người nhận một việc bất kỳ người ấy biết, rồi gạch cả hai.
>
> **Vì sao đủ, trường hợp thứ hai:** nếu một nhóm nhỏ hơn $S$ có $\lvert N(S)\rvert=\lvert S\rvert$, hãy chia cho nhóm ấy trước. Khi đó một nhóm $T$ trong những người còn lại vẫn biết ít nhất $\lvert T\rvert$ việc ở ngoài $N(S)$.
>
> **Số cạnh đều nhau:** nếu mỗi người biết $k$ việc và mỗi việc có $k$ người biết, với $k\ge1$, thì có ghép cặp hoàn hảo.

$\lvert S\rvert$ đọc là "số phần tử của $S$", còn $N(S)$ đọc là "các đỉnh kề của $S$". Một bảng mà mỗi hàng chứa đúng $n$ thứ như nhau, và không cột nào có một thứ lặp lại, gọi là **hình chữ nhật Latin**. Theo quy tắc cuối cùng, bao giờ cũng viết thêm được một hàng, cho đến khi đủ $n$ hàng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Nhóm bị thiếu | Ba người trên ghế băng, hai việc | Có lý do gói trong một dòng vì sao không được |
| Định lý Hall | Không có ghế băng nào thì không ai ở lại | Biết là có cách chia trước khi tìm ra cách chia |
| Dư một việc | Đĩa bánh còn đầy, khách lấy một cái cũng không sao | Cho đi một việc mà không hỏng |
| Vừa khít | Cô làm vườn với mấy ngọn đèn | Thấy ai phải được chia trước |
| Số dải ruy băng đều nhau | Mười hai dải cần bốn việc | Yên tâm mà khỏi phải xem từng nhóm |

## Thử nghĩ xem

1. Ann biết việc 1 và 2, Ben biết 2 và 3, Carl biết 1 và 3, Dora biết 1, 2 và 3, Emil biết 3, 4 và 5. Có chia được cho mỗi người một việc không? Nếu không, hãy viết lý do trong một dòng.
2. Có danh sách ba người nào mà hai người bất kỳ gộp lại đều biết ít nhất ba việc, vậy mà vẫn không chia được không?
3. Trong một buổi khiêu vũ, mỗi bạn trai quen đúng bốn bạn gái, mỗi bạn gái quen đúng bốn bạn trai. Số bạn trai có nhất thiết bằng số bạn gái không? Có thể cho tất cả cùng nhảy một lúc, ai cũng nhảy với người mình quen không?

::: {.answers}
**Lời giải.** 1. Không. Ann, Ben, Carl và Dora là bốn người mà chỉ biết ba việc 1, 2 và 3. 2. Có. Cho một người không biết việc nào, còn hai người kia cùng biết ba việc như nhau. Khi ấy hai người bất kỳ gộp lại đều biết ba việc, nhưng riêng một người thì thiếu. Phải xem cả những nhóm chỉ có một người. 3. Cả hai câu đều là có. Hãy đếm số cặp quen nhau: mỗi bạn trai góp bốn, mà mỗi bạn gái cũng góp bốn, nên số bạn trai bằng số bạn gái. Và theo phép tính với các dải ruy băng thì không nhóm nào thiếu.
:::

## Ghi chú lịch sử

**Dấu hiệu của sự sống.** Định lý này có từ năm 1935 và mang tên Philip Hall ở Cambridge. Vài năm trước đó, trường của ông đã phải lo cho ông. Năm 1931 người ta báo rằng khó lòng gia hạn cho ông lần thứ hai, trừ khi ông tỏ ra có dấu hiệu của sự sống về mặt toán học. Đến lúc ấy ông mới công bố một bài ngắn. Rồi dấu hiệu cũng đến, và ông trở thành một trong những nhà đại số có tiếng nhất thời ấy. Ông nhút nhát đến nỗi có lần Olga Taussky-Todd gọi ông là người ẩn dật nhất Cambridge. Ông đáp rằng Turing còn hơn. Trong chiến tranh ông làm việc ở Bletchley Park, giải mật mã của Ý rồi của Nhật, và để làm việc đó ông đã học chừng 1500 chữ Nhật.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Philip Hall", MacTutor History of Mathematics.*
