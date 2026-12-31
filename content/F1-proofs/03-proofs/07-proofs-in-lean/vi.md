---
title: Chiếc đinh còn thiếu
form: 2
quote: "Đinh cong xin bỏ lại vào hộp. Đừng đóng lại vào cầu."
by: "Nắp hộp đinh của bác Ponver"
---

Ở ô cửa nhỏ của trạm thu phí, không ai chào buổi sáng. Người thư ký cầm tờ giấy, đọc, rồi trả lại kèm một câu thật ngắn. Tờ giấy của Oliver quay về khi cậu còn đang cúi chào. Câu ấy là "không được".

Đó là chứng minh hay nhất của hai bạn, cái chứng minh của ngày thứ ba: nếu bình phương của một số nguyên chẵn thì số nguyên ấy chẵn. Oliver đã chép lại bằng nét chữ đẹp nhất của mình và buộc thêm một dải ruy băng. Trong đó chỉ có ba tấm ván. Alice đã đi qua ba tấm ấy, bác Ponver cũng đã đi qua.

Sau tấm thứ nhất có một vết bút chì nhỏ.

| Tấm | Câu | Trả lời |
|---:|---|---|
| 1 | Cho $n$ là số nguyên không chẵn. Khi đó $n$ lẻ | không được |
| 2 | Khi đó $n^2$ lẻ, theo 3.2 | chưa đọc |
| 3 | Vậy $n^2$ không chẵn | chưa đọc |

Một số đã không chẵn thì ngoài lẻ ra còn có thể là gì nữa? Người thư ký thấy thiếu cái gì?

![Hình 1. Ô cửa nhỏ có song sắt. Tờ giấy đi vào, rồi quay ra kèm một câu ngắn.](figs/01-vi.svg)

## Điều ai cũng biết

Oliver sửa tờ giấy. Buổi sáng hôm ấy cậu thử bốn lần.

| Cái mới trên tờ giấy | Trả lời |
|---|---|
| Tấm thứ nhất, viết to gấp đôi | không được |
| "Điều này ai cũng biết" | không được |
| "Giáo sư Abel cũng nghĩ thế" | không được |
| Một chiếc bánh quy | không được |

Chiếc bánh quy cũng quay về. Người thư ký không khó tính. Anh ta chỉ làm một việc. Trong phòng có một cái tủ nhiều ngăn kéo, và trong các ngăn kéo là những định nghĩa, những quy tắc, cùng mọi định lý mà anh ta đã có lần kiểm tra. Với mỗi câu, người thư ký xem nó có phải là điều đã cho không, có nằm trong ngăn kéo nào không, hay có suy ra được từ những câu trước nhờ một quy tắc không. Nếu có thì đọc tiếp câu sau. Nếu không thì dừng và nói "không được".

Một chứng minh được viết đầy đủ đến mức từng bước kiểm tra được như vậy gọi là **chứng minh hình thức**. Trong thế giới của chúng ta, người thư ký là một chương trình máy tính. Có vài chương trình như thế, và chương trình trong cuốn sách này tên là **Lean**.

::: {.verse}
**Ô cửa nhỏ**

| Nộp tờ giấy đẹp mực xanh,
| Thưa: "Ai cũng biết, rành rành từ lâu."
| Tìm từng ngăn kéo, lắc đầu:
| "Điều ai cũng biết nằm đâu trong này?"
| Bánh quy tôi biếu tận tay,
| Vết chì vẫn nhắc: "Câu này vì sao?"
:::

## Hai từ tưởng là một

Trong lúc Oliver đi tìm một cây bút to hơn, Alice làm việc mà lúc nào cũng làm được: cô viết rõ các từ có nghĩa là gì. Cả hai định nghĩa cô đã có từ 3.2.

*$n$ không chẵn* nghĩa là: **không có** số nguyên $k$ nào mà $n=2k$.

*$n$ lẻ* nghĩa là: **có** một số nguyên $j$ mà $n=2j+1$.

Câu đầu nói rằng một thứ đang thiếu. Câu sau nói rằng một thứ đang có. Làm sao đi từ câu này sang câu kia?

| Số | Hai lần một số nguyên? | Hai lần một số nguyên cộng một? |
|---:|---|---|
| $6$ | $6=2\cdot3$ | không |
| $7$ | không | $7=2\cdot3+1$ |
| $-5$ | không | $-5=2\cdot(-3)+1$ |
| $\tfrac12$ | không | không |

Hàng cuối cho thấy chỗ khó. Số $\tfrac12$ không chẵn, mà cũng không lẻ. Vậy chỉ riêng "không chẵn" thì chưa dẫn đến "lẻ". Phải dùng đến việc $n$ là số nguyên, và phải biết một điều về số nguyên: *mỗi số nguyên đều chẵn hoặc lẻ.* Đó là câu ở ngã rẽ trong 3.5, rằng không có loại thứ ba. Hôm dựng cầu từ bờ bên kia, hai bạn đã dùng câu ấy mà chẳng nói gì. Một câu nhỏ bị thiếu như thế, ta sẽ gọi là một **chiếc đinh**, vì nó giữ hai tấm ván lại với nhau.

![Hình 2. Từ "không chẵn" có hai cánh cửa đi ra. Với số nguyên, câu ở ngã rẽ đóng một cánh lại.](figs/02-vi.svg)

Bây giờ bác Ponver cũng nhớ ra. Ngày thứ ba bác đã dừng ở đúng chỗ này, bút chì giơ lên. Bác định nói một điều gì đó, rồi thì đến giờ ăn súp.

Chính chiếc đinh ấy thì nằm trên cái gì? Khi chia một số nguyên cho $2$, số dư là $0$ hoặc $1$. Trường hợp đầu thì số ấy chẵn, trường hợp sau thì số ấy lẻ. Vì sao số dư lại như thế thì đến Chương 8 mới chứng minh, còn từ giờ đến đó ta tạm tin. Người thư ký thì không cần tin. Chiếc đinh ấy đã nằm trong một ngăn kéo, cùng với chứng minh của nó.

Alice viết thêm câu còn thiếu vào tờ giấy. Người thư ký đọc tấm 1, đọc chiếc đinh, đọc tấm 2, rồi nói "không được".

Lần này vết chì nằm sau tấm 3. *Vậy $n^2$ không chẵn.* Hai bạn biết rằng $n^2$ lẻ. Nhưng ai bảo một số lẻ thì không thể đồng thời chẵn? Lại là một điều ai cũng biết. Chiếc đinh này thì đã có sẵn. Đó là câu của vị khách nhỏ ở 3.4, và bác Ponver vẫn còn để trong túi. Alice bèn viết thêm cả câu đó.

| Câu | Nội dung | Nằm trên |
|---:|---|---|
| 1 | $n$ là số nguyên và không chẵn | chỗ bắt đầu |
| 2 | Mỗi số nguyên đều chẵn hoặc lẻ | chiếc đinh từ 3.5 |
| 3 | $n$ lẻ | câu 1 và câu 2 |
| 4 | $n^2$ lẻ | câu 3 và 3.2 |
| 5 | Không số nguyên nào vừa chẵn vừa lẻ | chiếc đinh từ 3.4 |
| 6 | $n^2$ không chẵn | câu 4 và câu 5 |

"Được," người thư ký nói.

Giọng anh ta y hệt như khi nói "không được". Oliver vẫn đưa cho anh ta chiếc bánh quy.

## Nét chữ của người thư ký

Ở ô cửa này người ta không viết bằng tiếng Việt. Đây là một trang mà người thư ký nhận. Trang ấy nói rằng tổng của hai số nguyên lẻ là số chẵn, tức là chứng minh đầu tiên của Alice và Oliver ở 3.2.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨j, hj⟩
  exact ⟨k + j + 1, by omega⟩
```

Bạn không cần tự viết được trang này. Nhưng bạn đọc được, vì bạn đã biết chứng minh. Ta đếm các hàng từ chữ `example`. Hàng đầu là điều cần chứng minh: với mọi $m$ và $n$ trong các số nguyên `ℤ`, nếu $m$ lẻ và $n$ lẻ thì $m+n$ chẵn. Sau chữ `by` là chứng minh.

| Từ | Nói theo lời của ta |
|---|---|
| `intro` | Cho $m$ và $n$ là số nguyên. Gọi hai điều "$m$ lẻ" và "$n$ lẻ" là `hm` và `hn` |
| `rcases hm` | Vì $m$ lẻ nên có một số $k$ mà $m=2k+1$. Gọi điều này là `hk` |
| `rcases hn` | Cũng vậy với $n$, bằng một chữ cái thứ hai là $j$ |
| `exact` | Đây là vật chứng, $k+j+1$. Phần tính toán do người phụ việc `omega` kiểm tra |

Trong khi ta viết, lúc nào Lean cũng cho xem hai danh sách: những gì đã có, và điều còn phải chứng minh. Trước điều thứ hai có dấu `⊢`. Đó chính là bờ bên này và bờ bên kia, và sau mỗi hàng thì khoảng trống lại hẹp đi.

![Hình 3. Cái đã có và cái cần có: sau hàng đầu, sau hàng thứ tư, và lúc kết thúc.](figs/03-vi.svg)

Còn đây là chứng minh có những chiếc đinh.

```lean
example (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  rw [Int.not_even_iff_odd] at hn
  have h2 : Odd (n ^ 2) := hn.pow
  rw [← Int.not_even_iff_odd] at h2
  exact h2 h
```

Hàng đầu cho ta điều `h`, "$n^2$ chẵn". Còn `Int.not_even_iff_odd` là tên của một ngăn kéo, trong đó có câu: *một số nguyên không chẵn khi và chỉ khi nó lẻ.*

| Hàng | Chữ | Nói theo lời của ta |
|---:|---|---|
| 2 | `by_contra hn` | Giả sử $n$ không chẵn. Vị khách này tên là `hn` |
| 3 | `rw [...] at hn` | Viết lại `hn` nhờ câu trong ngăn kéo. Giờ nó nói "$n$ lẻ": chiếc đinh thứ nhất |
| 4 | `have h2 ... := hn.pow` | Vậy ta có điều mới `h2`, "$n^2$ lẻ", vì lũy thừa của số lẻ là số lẻ |
| 5 | `rw [← ...] at h2` | Vẫn ngăn kéo ấy, đọc theo chiều ngược lại. Giờ `h2` nói "$n^2$ không chẵn": chiếc đinh thứ hai |
| 6 | `exact h2 h` | `h2` mâu thuẫn với `h`, và khách phải ra về |

Đó chính là những tấm ván trên tờ giấy. Chỉ có đoạn cuối là mới: câu "$n^2$ không chẵn" được đặt bên cạnh điều đã cho `h`, nên trang này là một chứng minh phản chứng. Nếu bỏ hàng thứ ba đi thì người thư ký nói "không được". Chúng tôi đã thử.

![Hình 4. Hai chiếc đinh nằm trong cùng một ngăn kéo. Một chiếc đóng từ phía trước, chiếc kia đóng từ phía sau.](figs/04-vi.svg)

## Một chữ "được" chẳng để làm gì

Thế rồi Oliver đâm ra bạo dạn. Cậu nộp một định lý của riêng mình: *nếu một số nguyên vừa chẵn vừa lẻ thì nó bằng $1000$.* Người thư ký nói "được".

Oliver muốn đem đóng khung. Nhưng câu ấy là một cây cầu mà không ai bước lên được. Không có số nguyên nào vừa chẵn vừa lẻ, nên lời hứa chẳng bao giờ phải thực hiện, và theo Chương 1 thì nó đúng. Nó đúng y như câu "mọi con voi trong cái cốc rỗng này đều màu xanh".

![Hình 5. Một cây cầu tốt, có chứng minh, và không có ai đi qua nó được.](figs/05-vi.svg)

Người thư ký đã kiểm tra chứng minh. Còn câu ấy có nói đúng điều Oliver muốn nói hay không thì anh ta không biết được. Phải có người đọc hàng đầu và nghĩ về nó, và đó là việc của con người. Hai chữ "không được" cũng phải hiểu cho đúng.

| Trả lời | Nghĩa là | Không có nghĩa là |
|---|---|---|
| được | mỗi bước của chứng minh này đều có lý do | câu ấy nói đúng điều bạn muốn nói |
| không được | tờ giấy này chưa phải là chứng minh | câu ấy sai |

Câu về bình phương chẵn thì hôm thứ ba đã đúng rồi, và chứng minh cũ cũng chẳng gian dối gì. Khi người viết cho người đọc, có thể bỏ qua một chiếc đinh mà người đọc tự đóng vào được. Người thư ký chỉ hỏi xem chiếc đinh ấy có thật hay không. Phần lớn các lần là có. Thỉnh thoảng người ta tìm nó rất lâu, và ô cửa này được dựng lên chính vì những lần như thế.

## Con đường đã đi

![Hình 6. Chứng minh của ngày thứ ba với hai chiếc đinh. Cả hai đều nằm trên đá.](figs/06-vi.svg)

Tờ giấy có chữ "được" được treo trong trạm thu phí, và bác Ponver đóng tờ có chữ "không được" ngay bên cạnh. Bên dưới bác khắc nung mấy câu vào gỗ:

::: {.verse}
**Chiếc đinh**

| Ván tốt, dây cũng bền,
| Không câu nào nói sai.
| Chúng tôi cùng bước lên,
| Hát vang suốt nhịp dài.
|
| Nhìn xuống, chẳng thấy đinh:
| Chỗ ấy còn để trống.
| Cái đinh trong đầu mình,
| Chưa ai đem ra đóng.
:::

Đó là truyện cuối cùng của tuần này, nhưng chưa phải là buổi tối cuối cùng. Bác Ponver cầm đèn, mở cửa xưởng. Giữa xưởng có một cây cầu nhỏ xếp bằng que diêm, trong đó có đủ các tấm ván của một chứng minh. Bác bảo mỗi người được rút đúng một mảnh. Muốn cho đổ nhiều nhất thì bạn rút mảnh nào?

## Bí mật toán học

> **Cái đã thiếu.** Với mỗi số nguyên $n$: $n$ không chẵn khi và chỉ khi $n$ lẻ.
>
> **Người thư ký kiểm tra cái gì.** Chứng minh hình thức là một danh sách các bước viết bằng một ngôn ngữ cố định. Một chương trình như Lean chỉ nhận nó nếu mỗi bước suy ra được, theo các quy tắc, từ giả thiết, từ định nghĩa và từ những gì đã chứng minh trước đó.

Cách đọc: câu thứ nhất là hai câu, như mọi khi có "khi và chỉ khi". "Không chẵn thì lẻ" nói rằng không có loại thứ ba. "Lẻ thì không chẵn" nói rằng không số nguyên nào thuộc cả hai loại. Mỗi câu cần một chứng minh riêng.

Truyện trước cũng viết vừa một trang cho người thư ký. `¬` nghĩa là "không", `ℕ` là các số tự nhiên $0,1,2,3$ và tiếp theo nữa, còn `Nat.Prime` nghĩa là "là số nguyên tố".

```lean
example : ¬ ∀ n : ℕ, Nat.Prime (n ^ 2 + n + 41) := by
  intro h
  have h40 := h 40
  norm_num at h40
```

Kho ngăn kéo mà Lean dùng ở đây tên là Mathlib. Cả ba trang đều lấy từ cẩm nang Math 3.0, cuốn giáo trình đi cùng với những truyện này, và chúng tôi đã đưa chúng qua Lean thêm một lần nữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chứng minh hình thức | Người thư ký có ngăn kéo mà không có ý kiến | Để từng bước đều được kiểm tra |
| Chiếc đinh còn thiếu | "Không chẵn" và "lẻ", ở giữa có khe hở | Tìm những bước ai cũng làm mà không ai viết |
| Viết rõ nghĩa của từ | Cái gì đang thiếu, cái gì đang có | Xem hai từ có thật sự nói cùng một điều không |
| Điều cần chứng minh và điều đã có | Bờ bên kia và bờ bên này | Biết còn phải làm gì |
| Chữ "được" chẳng để làm gì | Cây cầu không ai bước lên được | Nhớ tự mình đọc điều được chứng minh |

## Thử nghĩ xem

1. Một tờ giấy ghi: "$x^2=9$. Vậy $x=3$." Người thư ký đặt vết chì ở đâu? Phải thêm gì vào tờ giấy để bước ấy đúng?
2. Có người viết: "Nếu $n$ là một số và không dương thì $n$ âm." Thiếu chiếc đinh nào? Hãy tìm trường hợp mà người viết đã quên.
3. Hãy đọc trang về số $40$. Hàng nào là bước chân của Oliver lên tấm ván?

::: {.answers}
**Lời giải.** 1. Sau câu "vậy $x=3$". Từ $x^2=9$ chỉ suy ra được $x=3$ hoặc $x=-3$. Nếu tờ giấy ghi thêm rằng $x$ dương thì bước ấy đúng. 2. Thiếu câu nói rằng không có loại thứ ba, mà ở đây câu ấy sai: $0$ không dương và cũng không âm. Chiếc đinh này không rèn được. Phải sửa chính điều cần chứng minh, ví dụ thành "âm hoặc bằng $0$". 3. `have h40 := h 40`. Vị khách `h` nói rằng mọi số ấy đều nguyên tố, và ở đây khách bị hỏi về số $40$. Ở hàng cuối, người phụ việc `norm_num` tính ra $1681$, thấy rằng nó không nguyên tố, và khách bị bác bỏ.
:::

## Ghi chú lịch sử

**Chiếc đinh còn thiếu của Euclid.** Trong Quyển VII của bộ *Cơ sở*, định nghĩa thứ bảy nói số lẻ là gì: là số không chia được thành hai phần bằng nhau, *hoặc* là số hơn kém một số chẵn đúng một đơn vị. Đó là hai cách mô tả, còn việc chúng cùng chỉ những số như nhau thì ở đó không được chứng minh. David Joyce nhận xét điều này trong bản in của ông. Ông nói thêm rằng một mệnh đề về sau, IX.22, có dùng bước ấy, và mệnh đề này cùng nhiều mệnh đề dựa vào nó chưa được chứng minh trọn vẹn chừng nào khe hở chưa được lấp. Đó chính là chiếc đinh trong truyện này.

*Nguồn: David E. Joyce, "Euclid's Elements", phần dẫn giải cho Định nghĩa VII.7 và Mệnh đề IX.22, Đại học Clark.*

**Người thư ký cho một chứng minh rất dài.** Xếp những quả cầu bằng nhau thế nào cho khít nhất? Năm 1998, Samuel Ferguson và Thomas Hales có một chứng minh rằng cách xếp của người bán hoa quả là tốt nhất. Các nhà phản biện thấy nó khó kiểm tra đến mức mãi năm 2006 nó mới được in đầy đủ, mà vẫn không kèm theo sự xác nhận trọn vẹn của họ. Năm 2003, Hales công bố một dự án để từng bước được kiểm tra bằng những chương trình cùng loại với người thư ký. Bản báo cáo về công việc đã hoàn thành ra mắt vào tháng 1 năm 2015. Phần khó nhất cần khoảng $5000$ giờ máy tính.

*Nguồn: Thomas Hales và những người khác, "A formal proof of the Kepler conjecture", arXiv 1501.02155.*
