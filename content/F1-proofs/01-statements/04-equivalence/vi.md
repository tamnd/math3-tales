---
title: Hai tấm biển, một ý nghĩa
form: 2
quote: "Hôm nay hai hành khách của tôi vừa đồng ý với nhau. Tôi chưa bao giờ lo đến thế."
by: "Cô Vernaxa, trong sổ trực tàu"
---

Sơn đã khuấy, tấm gỗ đã lau sạch, chỉ còn mỗi việc là không ai biết phải viết gì lên đó.

Tấm biển rơi xuống bùn là biển của chỗ bẻ ghi phía sau ngã ba. Ghi là đoạn ray ngắn xoay được, đưa tàu sang đường này hay đường kia. Ghi mà kẹt thì tàu chạy vào chỗ không nên vào. Cạnh ghi có một ngọn đèn đỏ, và cạnh đèn là tấm biển chưa đổ. Biển ấy ghi: *Nếu ghi kẹt thì đèn đỏ sáng.*

Tấm biển mất chữ cũng nói đúng điều ấy, cô Vernaxa kể, nhưng mở đầu bằng ngọn đèn. Biển đó viết cho bác tài. Từ xa bác đã trông thấy đèn, còn mấy thanh ray lẫn trong cỏ có kẹt hay không thì bác chịu. "Mở đầu bằng ngọn đèn," cô dặn, "và đừng nói thêm điều gì mà tấm biển kia không nói."

![Hình 1. Chỗ bẻ ghi, ngọn đèn đỏ, tấm biển còn đứng và tấm gỗ chưa có chữ.](figs/01-vi.svg)

Cậu Oliver xoay ngược câu lại. *Nếu đèn đỏ sáng thì ghi kẹt.* Cô bé Alice lắc đầu, vì đó là mệnh đề đảo, mà lúc trưa mệnh đề đảo đã sai. Cô giữ nguyên thứ tự và thêm vào hai chữ "không". *Nếu ghi không kẹt thì đèn đỏ không sáng.* Rồi hai bạn đặt hai tờ giấy cạnh nhau và thử cả bốn trường hợp. Trường hợp nào hai tờ cũng cho cùng một câu trả lời. Họ bắt tay nhau. Hai người, hai cách, mà ra cùng một kết quả thì ắt phải đúng.

Oliver treo tờ giấy của mình lên, xem trông thế nào.

## Bác tài đi tìm chỗ hỏng

Một chuyến tàu hàng chạy tới. Bác tài thấy đèn đỏ, đọc tờ giấy, rồi kéo phanh. Bác trèo xuống, cầm kính lúp soi hết thanh ray này tới thanh ray khác. Trên ray có một con ốc sên. Ngoài ra thì ghi tốt nguyên. Đèn sáng là vì cô Vernaxa đang lau đèn, mà lau đèn thì phải bật lên mới thấy chỗ bẩn.

::: {.verse}
**Bác tài và con ốc sên**

| Đèn kia đỏ rực bên đường,
|     Bác tài dừng lại, khẩn trương xuống tàu.
| Soi ghi, nào có kẹt đâu,
|     Chỉ con ốc nhỏ ngẩng đầu nhìn qua.
| "Tôi đang thử bóng thôi mà,"
|     Trưởng tàu cười bảo, thật thà giơ tay.
| Ghi mà kẹt, đỏ đèn ngay,
|     Đỏ đèn chưa chắc ghi này kẹt đâu.
:::

Gọi $p$ là *ghi kẹt*, $q$ là *đèn đỏ sáng*. Đây là tấm biển cũ và hai tờ giấy, với đủ bốn trường hợp.

| $p$ | $q$ | Tấm biển $p\Rightarrow q$ | Oliver $q\Rightarrow p$ | Alice $\lnot p\Rightarrow\lnot q$ |
|:---:|:---:|:---:|:---:|:---:|
| Đ | Đ | Đ | Đ | Đ |
| Đ | S | **S** | Đ | Đ |
| S | Đ | Đ | **S** | **S** |
| S | S | Đ | Đ | Đ |

Hãy nhìn hai cột cuối. Hai cột giống nhau ở mọi hàng, nên cái bắt tay về phần đó không sai. Nhưng không cột nào giống cột của tấm biển. Ở hàng thứ ba, đèn sáng mà ghi vẫn tốt, tấm biển giữ lời còn hai tờ giấy đều sai. Ở hàng thứ hai thì ngược lại, và hàng này mới nguy hiểm: ghi kẹt, đèn tắt, mà hai tờ giấy chẳng thấy có gì lạ. Hai người đồng ý với nhau thì chưa có nghĩa là họ đồng ý với tấm biển.

## Vừa xoay ngược, vừa thêm "không"

Oliver đã xoay câu mà không thêm chữ "không" nào. Alice đã thêm hai chữ "không" mà không xoay câu. Nếu làm cả hai việc thì sao? *Nếu đèn đỏ không sáng thì ghi không kẹt.* Câu này mở đầu bằng ngọn đèn, đúng như lời dặn. Chỉ còn phải xem có nói cùng một điều hay không.

| $p$ | $q$ | $\lnot q$ | $\lnot p$ | $\lnot q\Rightarrow\lnot p$ | Tấm biển $p\Rightarrow q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| Đ | Đ | S | S | Đ | Đ |
| Đ | S | Đ | S | S | S |
| S | Đ | S | Đ | Đ | Đ |
| S | S | Đ | Đ | Đ | Đ |

Hai cột cuối giống nhau từ trên xuống dưới. Hai công thức có cùng giá trị ở mọi hàng gọi là **tương đương logic**, và người ta viết $p\Rightarrow q\equiv\lnot q\Rightarrow\lnot p$. Câu vừa xoay ngược vừa thêm hai chữ "không" gọi là **mệnh đề phản đảo**. Lần này thử hết các trường hợp là đã chứng minh xong. Buổi sáng, sau mỗi số đã thử vẫn còn một số khác. Ở đây chỉ có bốn hàng, không có hàng thứ năm, dù $p$ và $q$ nói về chuyện gì đi nữa, và ta đã xem đủ cả bốn.

Không cần bảng cũng thấy được. Bác tài thấy đèn tắt và nghĩ: ghi mà kẹt thì đèn đã sáng. Đèn không sáng, vậy ghi không kẹt. Trên hình có hai vòng, vòng "ghi kẹt" nằm trong vòng "đèn sáng". Ai đứng ngoài vòng lớn thì cũng đứng ngoài vòng nhỏ.

![Hình 2. Tấm biển vẽ thành hai vòng. Điểm nào ở ngoài vòng lớn thì cũng ở ngoài vòng nhỏ.](figs/02-vi.svg)

Vậy mỗi câu "nếu, thì" có ba người họ hàng. Mệnh đề đảo và câu của Alice, gọi là **mệnh đề phản**, tương đương với nhau, nhưng chỉ có mệnh đề phản đảo mới tương đương với chính câu "nếu, thì" ấy. Số 6 cho thấy điều đó. Câu *nếu một số chia hết cho 4 thì số đó chẵn* là đúng, và câu *nếu một số lẻ thì số đó không chia hết cho 4* cũng đúng. Còn hai câu *nếu một số chẵn thì số đó chia hết cho 4* và *nếu một số không chia hết cho 4 thì số đó lẻ* đều bị số 6 phá hỏng.

![Hình 3. Bốn câu trong một họ. Hai câu tương đương thì nối với nhau bằng vạch đôi.](figs/03-vi.svg)

## Từng bước nhỏ một

Lập bảng thì không cần nghĩ ra ý gì hay, nhưng với năm chữ cái, bảng dài tới 32 hàng. Còn một cách khác: đổi câu từng chút một, sao cho sau mỗi bước, giá trị vẫn y nguyên.

Bước đầu tiên bỏ mũi tên. Tấm biển chỉ sai khi ghi kẹt mà đèn tắt. Vậy tấm biển nói rằng *ghi không kẹt, hoặc đèn sáng*, vì câu "hoặc" này cũng chỉ sai trong mỗi trường hợp ấy. Viết bằng ký hiệu: $p\Rightarrow q\equiv\lnot p\lor q$. Các bước sau còn nhỏ hơn. Trong câu "hoặc", hai phần đổi chỗ cho nhau được. Và hai chữ "không" chồng lên nhau thì triệt tiêu, vì ai quay lưng hai lần thì lại nhìn về phía trước.

$$\begin{aligned}p\Rightarrow q&\equiv\lnot p\lor q&&\text{bỏ mũi tên}\\&\equiv q\lor\lnot p&&\text{đổi chỗ}\\&\equiv\lnot(\lnot q)\lor\lnot p&&\text{thêm hai chữ không}\\&\equiv\lnot q\Rightarrow\lnot p&&\text{mũi tên trở lại}\end{aligned}$$

![Hình 4. Câu văn đổi dần từng bước nhỏ, còn giá trị thì không đổi.](figs/04-vi.svg)

Dòng cuối chính là bước đầu tiên đọc từ phải sang trái, với $\lnot q$ ở chỗ của $p$ và $\lnot p$ ở chỗ của $q$. Làm vậy được, vì bước ấy đúng với hai mệnh đề bất kỳ. Ta cũng được phép đổi một phần nằm trong một câu dài, vì phần còn lại của câu chỉ nhìn thấy giá trị của phần ấy, cũng như quả chuông chỉ nhìn thấy đèn.

Bây giờ cũng nói được phủ định của câu "nếu, thì" là gì. Nhiều người sẽ đáp: *Nếu ghi kẹt thì đèn đỏ không sáng.* Nhưng khi ghi không kẹt, câu này và tấm biển đều đúng, mà một câu và phủ định của câu ấy thì không bao giờ cùng đúng. Phủ định của tấm biển là trường hợp duy nhất phá được tấm biển: *ghi kẹt, và đèn đỏ không sáng,* tức là $p\land\lnot q$. Đó chẳng phải là một câu "nếu" nữa.

## Biên bản của thanh tra

Trên cột đèn có dán tờ biên bản về ngọn đèn và quả chuông báo: *Đèn và chuông không phải cả hai đều tốt.* Oliver đã cầm bút viết giấy xin một chiếc đèn mới và một quả chuông mới.

![Hình 5. Bốn trường hợp của đèn và chuông. Biên bản cho phép ba trường hợp, và chỉ một trong ba là cả hai cùng hỏng.](figs/05-vi.svg)

"Không phải cả hai đều tốt" nghĩa là có ít nhất một thứ hỏng. Phải viết "không thứ nào tốt" thì mới là cả hai cùng hỏng. Gọi $a$ là *đèn tốt*, $b$ là *chuông tốt*, thì

$$\lnot(a\land b)\equiv\lnot a\lor\lnot b\qquad\text{và}\qquad\lnot(a\lor b)\equiv\lnot a\land\lnot b.$$

Đó là hai **luật De Morgan**. Chữ "không" đi vào trong ngoặc thì lật từng phần, và lật cả "và" thành "hoặc", "hoặc" thành "và". Lý do gói trong một dòng. "Cả hai" hỏng ngay khi một phần hỏng, còn "ít nhất một" chỉ hỏng khi mọi phần cùng hỏng. Với các số cũng thế: phủ định của *số chẵn và lớn hơn 10* là *số lẻ, hoặc không quá 10*. Số 4 cần đến chữ "hoặc" ấy, vì số 4 không lớn hơn 10, mà cũng chẳng phải số lẻ.

Có những luật như thế, ta tính với các câu gần giống như tính với các số.

| Luật | Với các số | Với các mệnh đề |
|---|---|---|
| Đổi chỗ | $3+4=4+3$ | $p\lor q\equiv q\lor p$, và với $\land$ cũng vậy |
| Phân phối kiểu thứ nhất | $2\cdot(3+4)=2\cdot3+2\cdot4$ | $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$ |
| Phân phối kiểu thứ hai | không được: $2+3\cdot4=14$, mà $(2+3)\cdot(2+4)=30$ | $p\lor(q\land r)\equiv(p\lor q)\land(p\lor r)$ |

Ở hàng cuối, các mệnh đề làm được một việc mà các số không làm được. Nếu $p$ đúng thì cả hai vế đều đúng. Nếu $p$ sai thì cả hai vế đều có giá trị của $q\land r$. Không có trường hợp thứ ba, nên đó cũng là một chứng minh.

Alice giữ tấm gỗ, Oliver quét sơn: NẾU ĐÈN ĐỎ KHÔNG SÁNG THÌ GHI KHÔNG KẸT. Con ốc sên lúc ấy đã bò sang thanh ray bên kia, không còn gì nguy hiểm.

## Con đường đã đi

![Hình 6. Điều gì dựa trên điều gì. Bảng đỡ lấy mấy luật nhỏ đầu tiên, và các luật ấy đỡ phần còn lại.](figs/06-vi.svg)

::: {.verse}
**Lật biển**

| Chỉ xoay ngược tấm biển:
| Thành một câu khác rồi.
| Chỉ thêm hai chữ "không":
| Cũng lạc như thế thôi.
|
| Vừa xoay lại vừa thêm,
| Thì y nguyên lời cũ.
| Muốn tin chắc điều ấy,
| Xem bốn hàng là đủ.
|
| Chữ "không" vào trong ngoặc,
| "Và" hóa "hoặc" liền tay.
| Gặp "hoặc" thì hóa "và",
| Luật này nhớ cho hay.
:::

Tấm biển mới nói đúng điều tấm biển cũ đã nói, không hơn, và người ta chỉ cần có thế. Nhưng tối nay mọi người sẽ ra sân ga, mà ở đó treo mấy tấm biển, tấm nào cũng đúng. Không tấm nào bảo chuyến tàu đêm chạy từ sân ga số mấy. Mấy câu ghép lại với nhau có nói được một điều mà không câu nào nói ra hay không?

## Bí mật toán học

> **Định nghĩa.** Hai công thức $A$ và $B$ **tương đương logic**, viết là $A\equiv B$, nếu chúng có cùng giá trị ở mọi hàng của bảng chân trị.
>
> **Mệnh đề phản đảo.** $p\Rightarrow q\equiv\lnot q\Rightarrow\lnot p$. Mệnh đề đảo $q\Rightarrow p$ và mệnh đề phản $\lnot p\Rightarrow\lnot q$ tương đương với nhau, và không tương đương với $p\Rightarrow q$.
>
> **Phép kéo theo không có mũi tên.** $p\Rightarrow q\equiv\lnot p\lor q$, và $\lnot(p\Rightarrow q)\equiv p\land\lnot q$.
>
> **De Morgan.** $\lnot(p\land q)\equiv\lnot p\lor\lnot q$ và $\lnot(p\lor q)\equiv\lnot p\land\lnot q$.
>
> **Các luật khác.** $\lnot\lnot p\equiv p$. Các phần của một câu "và" đổi chỗ được, nhóm lại cách nào cũng được, và với "hoặc" cũng vậy. Mỗi phép phân phối được vào phép kia. $p\land p\equiv p$ và $p\lor p\equiv p$.
>
> **Hai mũi tên.** $p\Leftrightarrow q\equiv(p\Rightarrow q)\land(q\Rightarrow p)$.

$A\equiv B$ đọc là "A tương đương với B". Dấu $\equiv$ không phải là phích cắm thứ tư cho tấm bảng. Dấu ấy nói về hai công thức, rằng chúng khớp nhau ở mọi hàng, còn $p\Leftrightarrow q$ là một mệnh đề, đúng ở hàng này và sai ở hàng kia.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tương đương, $A\equiv B$ | Hai cột giống nhau từ trên xuống dưới | Thay một câu bằng câu khác dễ dùng hơn |
| Mệnh đề phản đảo | Bác tài dưới ngọn đèn tắt | Chứng minh câu "nếu, thì" từ đầu bên kia, như Chương 3 sẽ làm |
| Mệnh đề đảo và mệnh đề phản | Cái bắt tay trên hai tờ giấy sai | Nhắc rằng đồng ý với nhau chưa phải là chứng minh |
| $\lnot p\lor q$ | Ghi không kẹt, hoặc đèn sáng | Để tính toán với chữ "nếu" |
| $p\land\lnot q$ | Ghi kẹt mà đèn tắt | Biết phải tìm ra điều gì thì mới bác bỏ được câu "nếu, thì" |
| De Morgan | Biên bản của thanh tra | Đưa chữ "không" vào trong ngoặc |

## Thử nghĩ xem

1. Viết mệnh đề phản đảo và mệnh đề đảo của câu "Nếu là ngày lễ thì bác bán bánh mì ngủ dậy muộn." Câu nào nói cùng một điều với câu đã cho?
2. Cũng làm như thế với câu "Nếu một số tự nhiên có tận cùng là 5 thì số đó chia hết cho 5." Trong các câu ấy, câu nào đúng?
3. Viết phủ định mà không để chữ "không" đứng trước dấu ngoặc: (a) "Chìa khóa ở trong nồi và con mèo ở trên mái nhà." (b) "Nếu ấm nước reo thì trà đã xong."

::: {.answers}
**Lời giải.** 1. Mệnh đề phản đảo là "Nếu bác bán bánh mì không ngủ dậy muộn thì hôm ấy không phải ngày lễ", và câu này nói cùng một điều. Mệnh đề đảo là "Nếu bác bán bánh mì ngủ dậy muộn thì hôm ấy là ngày lễ". 2. Câu đã cho đúng, và mệnh đề phản đảo cũng đúng: "Nếu một số tự nhiên không chia hết cho 5 thì số đó không có tận cùng là 5". Mệnh đề đảo "Nếu số đó chia hết cho 5 thì có tận cùng là 5" sai, cứ nhìn số 10 thì thấy. 3. (a) Chìa khóa không ở trong nồi, hoặc con mèo không ở trên mái nhà. (b) Ấm nước reo mà trà chưa xong.
:::

## Ghi chú lịch sử

**Người có hai điều luật mang tên mình.** Augustus De Morgan sinh năm 1806 ở Madura, Ấn Độ, và mất thị lực mắt phải ít lâu sau khi ra đời. Ông là giáo sư toán đầu tiên của trường University College ở London. Ông thích những chuyện lạ về con số. Năm 1864 ông ghi lại rằng mình đã được $x$ tuổi vào năm $x^2$. Ở đây $x$ là 43, vì $43^2=1849$, và $1849-43=1806$. Ngày nay hai điều luật về "không", "và", "hoặc" mang tên ông.

*Nguồn: MacTutor History of Mathematics, "Augustus De Morgan".*
