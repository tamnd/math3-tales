---
title: Đo mà không cần thước
form: 2
quote: "Chưa ai hỏi tôi rộng bao nhiêu. Người ta chỉ hỏi xi rô để đâu."
by: "Một cái bánh quế"
---

Oliver bảo trông cứ như cái khuôn bánh quế, và bà Hadrisk bảo cậu cứ việc nướng thử một cái. Mấy ngọn đèn mới đang sáng trong gian kho, và trên chiếc bàn dưới đèn có một tấm ván đóng đầy đinh. Đinh xếp thành hàng, thành cột, từ cây này sang cây kế bên lúc nào cũng xa bằng nhau. Bà Hadrisk chuyên vá buồm mà cả đời chưa có cái thước nào. Bà đã căng lên tấm ván một mảnh vải buồm.

Đó là miếng vá cho một cánh buồm. Người thợ may buồm bên kia bến cảng cắt vải mới theo ô, và một **ô** là hình vuông nhỏ nằm giữa bốn cây đinh cạnh nhau. Vì thế ông ấy cần một con số. Nhưng miếng vải này lại căng chéo, không có mép nào chạy dọc theo hàng đinh. Alice hỏi: "Mảnh này mấy ô ạ? Mà không có thước thì làm sao biết được ạ?"

![Hình 1. Mảnh vải chéo, nhìn từ trên xuống. Bốn cây đinh nằm dưới vải được vẽ đặc, bốn cây ở mép được vẽ thành vòng tròn rỗng.](figs/01-vi.svg)

Mảnh vải nào trong truyện này cũng có mép thẳng, và ở góc nào cũng có một cây đinh. Bạn hãy vẽ mảnh vải chéo lên giấy kẻ ô, lấy góc của các ô trên giấy làm đinh. Mảnh vải rộng mấy ô, và bạn chắc đến mức nào?

## Mỗi đinh một ô

"Bốn," Oliver nói. "Dưới vải có bốn cây đinh, mỗi cây ứng với một ô." Cậu thử ngay với mảnh vải nhỏ nhất có thể có, đúng một ô. Dưới mảnh ấy không có cây đinh nào, thành ra mảnh ấy rộng 0 ô. Cậu nhìn mảnh vải một lúc lâu. Bà Hadrisk ghim mẩu giấy lên tường: *Mỗi đinh bên trong một ô. Hỏng ngay ở mảnh nhỏ nhất.*

Vậy phải tính cả những cây đinh ở mép. Nhưng nếu tính chúng ngang với đinh bên trong thì mảnh một ô lại thành 4. Alice đưa ngón tay dọc theo một mép vải. "Với mấy cây đinh này, vải chỉ nằm về một phía," cô nói. "Vậy tính chúng một nửa." Thử thế là có lý. Hai bạn lấy năm mảnh vải mà nhìn bằng mắt cũng đếm được số ô.

![Hình 2. Năm mảnh vải có thể đếm số ô bằng mắt. Đinh vẽ đặc nằm bên trong, đinh vẽ rỗng nằm ở mép.](figs/02-vi.svg)

| Mảnh | Đinh bên trong | Đinh ở mép | Bên trong cộng nửa mép | Số ô |
|---|---:|---:|---:|---:|
| 1 | 0 | 4 | 2 | 1 |
| 2 | 0 | 6 | 3 | 2 |
| 3 | 2 | 10 | 7 | 6 |
| 4 | 0 | 6 | 3 | 2 |
| 5 | 0 | 12 | 6 | 5 |

Sai cả năm lần, mà lần nào cũng sai như nhau. Kết quả luôn thừa đúng một ô. Vậy đến cuối ta bớt đi một. Với mảnh vải chéo, ta có 4 cây bên trong, nửa số đinh ở mép là 2, bớt 1, được 5 ô.

Có đúng không? Mảnh vải chéo nằm vừa khít trong một cái hộp 3 nhân 3 ô. Phần còn thừa trong hộp là bốn tam giác vuông. Mỗi tam giác là một nửa của hình chữ nhật 2 nhân 1 ô, nên rộng 1 ô. Và 9 trừ 4 được 5.

![Hình 3. Mảnh vải chéo trong cái hộp chín ô. Mỗi tam giác trong bốn tam giác là một nửa của hai ô.](figs/03-vi.svg)

::: {.verse}
**Mảnh vải**

| Đinh trong mỗi chiếc một ô,
| Đinh viền mép vải chỉ cho nửa phần.
| Cuối cùng trừ một, một lần,
| Mèo nằm nghe đếm, chẳng cần cười ai.
:::

Sáu mảnh đều khớp. Nhưng vì sao mảnh thứ bảy cũng phải khớp? Và số 1 phải bớt đi kia là cái gì?

## Mỗi ô một đinh

Với hình chữ nhật, ta nhìn ra được số 1 ấy từ đâu đến. Cho mỗi ô chỉ tay vào cây đinh ở góc trên bên phải của mình. Khi đó không có hai ô nào chỉ vào cùng một cây đinh. Những cây nào được chỉ? Tất cả các đinh bên trong. Còn ở mép thì là những cây ở mép trên và mép phải, trừ hai cây ở hai đầu quãng đường này: góc trên bên trái và góc dưới bên phải.

Góc trên bên trái và góc dưới bên phải chia đường mép thành hai nửa dài bằng nhau. Nếu đi từ góc này đến góc kia, qua mép trên rồi xuống mép phải, ta gặp một nửa số đinh ở mép và thêm một cây, vì ta gặp cả hai đầu. Bỏ hai đầu ra thì còn một nửa số đinh ở mép, bớt một. Số 1 là đây.

Vậy quy tắc đúng với mọi hình chữ nhật, lớn đến đâu cũng đúng. Trong hình chữ nhật 4 nhân 3 ô có 6 cây đinh bên trong và 14 cây ở mép, mà 6 cộng 7 trừ 1 được 12.

## Đường may

Phần lớn mảnh vải không phải hình chữ nhật. Nhưng bà Hadrisk làm đúng như mọi người chỉ có vải vụn vẫn làm. Bà may. Bà đặt hai mảnh vải cạnh nhau sao cho hai mảnh có chung trọn một cạnh, rồi may liền lại dọc theo cạnh ấy.

![Hình 4. Hai mảnh vải có một cạnh chung, và mảnh vải sau khi may. Trên đường may có bốn cây đinh: hai cây ở hai đầu, hai cây ở giữa.](figs/04-vi.svg)

Bạn hãy lấy ngón tay đếm trên hình.

| | Mảnh trái | Mảnh phải | May liền |
|---|---:|---:|---:|
| Đinh bên trong | 7 | 5 | 14 |
| Đinh ở mép | 8 | 9 | 11 |
| Theo quy tắc | 10 | 8,5 | 18,5 |

Và 10 cộng 8,5 bằng 18,5. Nhưng 7 cộng 5 không phải là 14, 8 cộng 9 cũng không phải là 11. Chuyện gì đã xảy ra trên đường may?

Hãy lấy hai cây đinh nằm giữa hai đầu. Lúc trước, mỗi cây nằm ở mép mảnh trái, được tính một nửa, và cũng nằm ở mép mảnh phải, lại được tính một nửa. Cộng lại là một. Bây giờ cây đinh ấy nằm bên trong, và ở đó được tính một. Không có gì thay đổi.

Giờ đến hai cây ở hai đầu đường may. Lúc trước mỗi cây cũng được tính nửa này nửa kia. Nhưng may xong cây đinh ấy vẫn nằm ở mép, nên chỉ còn được tính một nửa. Vậy hai đầu cộng lại cho ta ít hơn trước 1.

Còn số 1 phải bớt đi ở cuối? Lúc trước ta bớt hai lần, mỗi mảnh một lần. Bây giờ ta chỉ bớt một lần. Vậy ở đây ta được nhiều hơn trước 1.

| | Ở hai mảnh rời | Ở mảnh đã may | Thay đổi |
|---|---:|---:|---:|
| Mỗi đinh giữa hai đầu | một nửa và một nửa | 1 | 0 |
| Hai đầu cộng lại | 2 | 1 | ít đi 1 |
| Số 1 ở cuối | bớt hai lần | bớt một lần | thêm 1 |

Ít đi một, thêm một, thế là vừa hòa. Trên đường may có bao nhiêu đinh cũng vậy. Con số quy tắc cho mảnh trái cộng với con số quy tắc cho mảnh phải đúng bằng con số quy tắc cho cả mảnh. Số ô cũng cộng lại như thế. Vậy nếu quy tắc đúng với hai trong ba mảnh thì cũng đúng với mảnh còn lại.

Điều này dùng được theo chiều xuôi, khi may, và cả theo chiều ngược, khi cắt bớt đi.

## Từ mảnh này sang mảnh khác

Bây giờ quy tắc có thể đi từ mảnh này sang mảnh khác.

![Hình 5. Bốn bước: hình chữ nhật, tam giác vuông là một nửa hình ấy, tam giác bất kỳ trong cái hộp, và mảnh vải bất kỳ cắt thành tam giác.](figs/05-vi.svg)

Quy tắc đúng với hình chữ nhật. Cắt hình chữ nhật từ góc này sang góc đối diện. Ta được hai tam giác vuông, và nếu xoay tấm ván nửa vòng thì tam giác này nằm đúng vào chỗ tam giác kia, đinh trùng với đinh. Vậy quy tắc cho hai tam giác cùng một con số. Hai con số cộng lại bằng cả hình chữ nhật, nên mỗi con số là một nửa. Thế là đúng.

Tam giác nào khác thì ta đặt vào một cái hộp vừa khít. Phần còn thừa trong hộp là những tam giác vuông, có khi thêm một hình chữ nhật nhỏ. Nếu cắt bỏ lần lượt từng phần thì sau mỗi nhát cắt quy tắc vẫn đúng, và cuối cùng chỉ còn lại tam giác ấy.

Còn một mảnh vải bất kỳ? Đó là một căn phòng có nhiều góc. Từ buổi tối thắp đèn, ta đã biết căn phòng nào như thế cũng cắt được thành tam giác, bằng những sợi dây nối góc với góc. Hãy may các tam giác liền lại, lần lượt từng cái một, và sau mỗi đường may quy tắc vẫn đúng. Vậy quy tắc đúng với mọi mảnh vải có đinh ở các góc, kể cả những mảnh chưa ai cắt bao giờ.

"Thế thì tính hình này đi," bà Hadrisk nói. Bà lấy các cây đinh A, B, C, D và E đúng ở chỗ của chúng trên bức tường nhà bà, rồi kéo căng sợi dây vòng quanh chúng, như hôm đầu tiên.

Ở mép có năm góc, thêm một cây đinh nằm giữa E và A, vậy là sáu. Oliver đếm đinh bên trong. "Ba mươi hai ạ," cậu nói, "cộng nửa của sáu, bớt một. Ba mươi tư."

"Ba mươi sáu chứ. Có hai cây ở dưới con mèo," bà Hadrisk nói.

![Hình 6. Sợi dây vòng quanh A, B, C, D và E trên tấm ván có các hàng đinh. Đường từ B đến E và đường từ C đến E cắt hình thành ba tam giác.](figs/06-vi.svg)

Hai bạn nhấc Euclid lên, và bên trong có 34 cây đinh. Alice thử lại bằng ba tam giác. ABE rộng 7 ô, BCE rộng 15,5 ô, CDE rộng 13,5 ô, cộng lại là 36.

Người giữ rừng cũng đếm như thế. Họ đặt một tấm phim trong có in các hàng chấm lên bản đồ, rồi đếm những chấm nằm trong khu rừng, chấm nào ở bìa rừng thì tính một nửa. Khu rừng không có chấm ở mọi góc, nên họ không được đúng diện tích, nhưng được một số gần đúng, và chấm càng dày thì càng gần.

Dấu hiệu để nhận ra cách này là các góc đều nằm đúng vào những điểm của một lưới ô. Khi đó ta được đếm thay vì đo. Với một mảnh vải tròn thì quy tắc không hứa gì cả. Với một cái lều thì quy tắc cũng chẳng cho gì. Bà Hadrisk từng thử với những cái cọc trong một cái thùng, xếp thành hàng, thành cột và thành tầng. Ba cọc giữ lều ở ba góc của một ô dưới mặt đất. Cọc thứ tư nằm phía trên góc thứ tư, cao một tầng, hoặc hai, hoặc năm.

![Hình 7. Ba cái lều, mỗi lều bốn cọc. Không có điểm nào khác của lưới nằm trong lều hay trên vải lều. Cọc thứ tư cao 1, 2 và 5 tầng.](figs/07-vi.svg)

Lần nào bên ngoài cũng có bốn cọc và bên trong không có điểm nào của lưới. Nhưng ba cái lều chứa được một phần sáu, hai phần sáu và năm phần sáu của một khối lập phương nhỏ, và nếu lên cao nữa thì muốn chứa bao nhiêu cũng được. Đếm thì như nhau mà lớn nhỏ lại khác nhau. Vậy với những cái lều, không ai tìm được quy tắc nào chỉ dựa vào hai số đếm ấy.

## Con đường đã đi

![Hình 8. Sáu bước, từ một mảnh vải chéo đến quy tắc cho mọi mảnh vải.](figs/08-vi.svg)

::: {.verse}
**Đường may**

| Nửa bên này, nửa bên kia,
| Kim khâu một mũi, hết chia hai đường.
| Hai đầu sợi chỉ phong sương
| Vẫn nằm ngoài mép, phải nhường một phần.
|
| Trước, ta trừ một hai lần,
| Nay trừ một bận, cái cân lại bằng.
| Ô vuông nho nhỏ dưới trăng
| May thành một cánh buồm căng lưng trời.
:::

Khi cánh buồm đã vá xong, bà Hadrisk tắt hết đèn, chỉ để lại một ngọn. Bà cho hai bạn một tấm bảng bần phẳng, một hộp ghim và một sợi dây thun mang về nhà. "Không dùng búa," bà nói và nhìn Oliver. Với một tấm bảng, mấy cái ghim và một sợi dây thun, khi không có ai cầm giúp đầu dây bên kia, ta tìm ra được những gì?

## Bí mật toán học

> Một điểm của mặt phẳng là **điểm nguyên** nếu cả hai tọa độ của điểm ấy đều là số nguyên. **Đa giác nguyên** là đa giác có mọi đỉnh là điểm nguyên.
>
> Gọi $I$ là số điểm nguyên nằm bên trong một đa giác nguyên, và $B$ là số điểm nguyên nằm trên biên, kể cả các đỉnh. Khi đó **diện tích** của đa giác là
>
> $$A=I+\frac B2-1.$$

Đơn vị diện tích là một ô. Chữ $I$ lấy từ từ tiếng Anh *inside*, nghĩa là bên trong, chữ $B$ lấy từ *boundary*, nghĩa là biên, tức là mép vải. Với mảnh vải chéo, $I=4$ và $B=4$, nên $A=4+2-1=5$.

Đường may viết bằng ký hiệu: một nhát cắt từ biên đến biên chia đa giác thành hai đa giác nguyên, và trên nhát cắt có $k$ điểm nguyên, kể cả hai đầu. Khi đó

$$I=I_1+I_2+(k-2),\qquad B=B_1+B_2-2k+2.$$

Thay vào công thức thì $k$ biến mất, và còn lại $A=A_1+A_2$.

Với hình chữ nhật $a$ nhân $b$ ô, $I=(a-1)(b-1)$ và $B=2a+2b$, mà $(a-1)(b-1)+(a+b)-1=ab$.

Những cái lều có đỉnh $(0;\ 0;\ 0)$, $(1;\ 0;\ 0)$, $(0;\ 1;\ 0)$ và $(1;\ 1;\ r)$, với thể tích $\tfrac r6$. Một chương trình nhỏ đã thử với mọi $r$ đến 39 rằng không có điểm nguyên nào khác nằm trong lều hay trên vải lều. Chứng minh cho mọi $r$ là một bài tập trong cuốn cẩm nang.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đếm bên trong, nửa số đinh ở mép, bớt một | Đinh đặc, đinh rỗng, và một cây bị bớt đi | Tìm diện tích mà không cần đo |
| Số 1 từ đâu ra | Mỗi ô chỉ vào cây đinh ở góc trên bên phải | Nhìn ra quy tắc trong hình chữ nhật |
| Đường may | Nửa với nửa thành một, chỉ hai đầu ở lại bên ngoài | Chuyển quy tắc từ hai mảnh sang mảnh thứ ba |
| Từ nhỏ đến lớn | Hình chữ nhật, tam giác vuông, tam giác, mảnh vải | Chứng minh cho mọi mảnh chứ không chỉ cho sáu mảnh |
| Những cái lều | Vẫn bốn cái cọc, mỗi lúc một cao | Thấy chỗ mà chỉ đếm thì không đủ |

## Thử nghĩ xem

1. Một mảnh vải rộng 10 ô, ở mép có 6 cây đinh. Bên trong có bao nhiêu cây?
2. Một tam giác chỉ có đinh ở ba góc, không còn cây nào khác ở bên trong hay ở mép. Tam giác ấy rộng mấy ô? Hãy vẽ hai tam giác như thế trông khác nhau.
3. Một mảnh vải 3 nhân 3 ô có một lỗ thủng: ô ở chính giữa bị cắt mất. Đinh ở mép lỗ cũng tính là đinh ở mép. Quy tắc cho kết quả nào, và kết quả đúng là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tám cây, vì 8 cộng 3 trừ 1 được 10. 2. Nửa ô, vì 0 cộng một rưỡi trừ 1 được một nửa. Một tam giác như thế là nửa của một ô. Một tam giác khác có các góc ở $(0;\ 0)$, $(3;\ 1)$ và $(5;\ 2)$: dài và mảnh, mà vẫn rộng đúng nửa ô. 3. Bên trong có 0 cây đinh, ở mép có 12 và 4 cây, nên quy tắc cho 7. Đúng ra là 8. Muốn may thành một cái vòng thì ở bước cuối phải may hai đường cùng lúc, tức là có bốn đầu chứ không phải hai. Ở các đầu ta mất đi 2, mà số 1 ở cuối chỉ trả lại 1.
:::

## Ghi chú lịch sử

**Georg Pick và tám trang giấy.** Người tìm ra quy tắc này là Georg Pick, sinh năm 1859 ở Viên và dạy học ở Praha. Ông cho in quy tắc ở đó năm 1899, trong một bài báo dài tám trang, và suốt một thời gian dài ít ai để ý đến. Mọi chuyện thay đổi khi Hugo Steinhaus đưa quy tắc vào cuốn sách toán bằng hình của mình, cuốn sách được đọc ở nhiều nước. Pick chơi đàn trong một nhóm tứ tấu, và ông là một trong những người đã mời được Albert Einstein về Praha năm 1911. Tháng 7 năm 1942 ông bị đưa vào trại Theresienstadt, và hai tuần sau ông mất ở đó, thọ 82 tuổi. Tên ông ở lại với những cây đinh mà người ta đếm.

*Nguồn: J. J. O'Connor và E. F. Robertson, [Georg Alexander Pick](https://mathshistory.st-andrews.ac.uk/Biographies/Pick/), MacTutor History of Mathematics, Đại học St Andrews.*
